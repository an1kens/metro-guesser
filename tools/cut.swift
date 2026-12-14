// Lifts the main subject out of a photo (Apple Vision). swift cut.swift in.jpg out.png
import Vision
import AppKit
let a=CommandLine.arguments
let img=CIImage(contentsOf:URL(fileURLWithPath:a[1]),options:[.applyOrientationProperty:true])!
let h=VNImageRequestHandler(ciImage:img)
let r=VNGenerateForegroundInstanceMaskRequest()
try h.perform([r])
guard let o=r.results?.first else{print("no subject");exit(1)}
let b=try o.generateMaskedImage(ofInstances:o.allInstances,from:h,croppedToInstancesExtent:true)
let c=CIImage(cvPixelBuffer:b)
try CIContext().writePNGRepresentation(of:c,to:URL(fileURLWithPath:a[2]),format:.RGBA8,colorSpace:CGColorSpace(name:CGColorSpace.sRGB)!)
print("ok",o.allInstances.count,c.extent.size)
