import ij.IJ;
import ij.ImagePlus;
import ij.gui.Roi;
import ij.io.RoiDecoder;
import ij.process.ByteProcessor;
import ij.process.ImageProcessor;
import java.nio.file.*;
import java.util.Arrays;
import java.util.zip.*;
import java.util.Enumeration;
public class VerifyArchives {
 static void check(boolean b, String s) { if(!b) throw new IllegalStateException(s); }
 static boolean matches(Roi r, ImageProcessor expected) {
  ByteProcessor a=new ByteProcessor(expected.getWidth(),expected.getHeight());
  a.setValue(255);a.fill(r);
  return Arrays.equals((byte[])a.getPixels(),(byte[])expected.getPixels());
 }
 public static void main(String[] args) throws Exception {
  Path root=Paths.get(args[0]);System.out.println("paper,view,selections,unit,units_per_pixel,verification");
  for(String job: Files.readAllLines(Paths.get(args[1]))) {
   String[] parts=job.split("\t");Path path=root.resolve(parts[0]).resolve("figures").resolve(parts[1]);
   int n=Integer.parseInt(parts[2]);
   try {
    ImagePlus source=IJ.openImage(path.resolve("source.tif").toString());
    int k=source.getOverlay()==null ? 0 : source.getOverlay().size();
    check(k==n,"overlay count "+k+" vs "+n);
    if(n>0) {
     ImagePlus masks=IJ.openImage(path.resolve("Masks.tif.zip").toString());
     check(masks.getStackSize()==n,"mask count");
     check(masks.getWidth()==source.getWidth() && masks.getHeight()==source.getHeight(),"dimensions");
     check(Math.abs(masks.getCalibration().pixelWidth-source.getCalibration().pixelWidth)<1e-7 && masks.getCalibration().getUnit().equals(source.getCalibration().getUnit()),"calibration");
     try(ZipFile z=new ZipFile(path.resolve("RoiSet.zip").toFile())) {
      int i=0; Enumeration<? extends ZipEntry> es=z.entries();
      while(es.hasMoreElements()) {
       ZipEntry entry=es.nextElement();
       Roi r=new RoiDecoder(z.getInputStream(entry).readAllBytes(),entry.getName()).getRoi();
       ImageProcessor expected=masks.getStack().getProcessor(i+1);
       check(matches(r,expected),"ROI mismatch "+i);
       check(matches(source.getOverlay().get(i),expected),"overlay mismatch "+i);
       i++;
      }
      check(i==n,"archive size");
     }
     masks.flush();
    } else {check(!Files.exists(path.resolve("RoiSet.zip")) && !Files.exists(path.resolve("Masks.tif.zip")),"stale file");}
    System.out.println(parts[0]+","+parts[1]+","+n+","+source.getCalibration().getUnit()+","+source.getCalibration().pixelWidth+",passed");
    source.flush();
   } catch(Exception e){System.out.println(parts[0]+","+parts[1]+","+n+",,,failed "+e.toString());}
  }
 }
}
