// render <cut.txt> <audio.wav> <out.mp4> [first last]   draws a cut list, one block of drawing orders per picture, and writes a video
import Foundation; import AVFoundation; import CoreGraphics; import ImageIO; import VideoToolbox
let A=CommandLine.arguments, W=1920, H=1080, FPS=60
let blocks=try! String(contentsOfFile:A[1],encoding:.utf8).components(separatedBy:"\n#\n")
let lo=A.count>4 ? Int(A[4])! : 0, hi=A.count>5 ? min(Int(A[5])!,blocks.count) : blocks.count
var cache=[String:CGImage](); let lock=NSLock()
func load(_ p:String)->CGImage?{ lock.lock(); let have=cache[p]; lock.unlock(); if let i=have {return i}; guard let s=CGImageSourceCreateWithURL(URL(fileURLWithPath:p) as CFURL,nil), let i=CGImageSourceCreateImageAtIndex(s,0,[kCGImageSourceShouldCacheImmediately:true] as CFDictionary) else {print("missing",p); return nil}; if !p.contains("/drv_"){lock.lock(); cache[p]=i; lock.unlock()}; return i }
let cs=CGColorSpace(name:CGColorSpace.sRGB)!
func draw(_ c:CGContext,_ b:String){
  c.saveGState(); c.translateBy(x:0,y:CGFloat(H)); c.scaleBy(x:1,y:-1); c.setFillColor(red:0,green:0,blue:0,alpha:1); c.fill(CGRect(x:0,y:0,width:W,height:H)); c.interpolationQuality = .none; c.setShouldAntialias(false); c.saveGState()
  for l in b.split(separator:"\n"){ let q=l.split(separator:"|").map(String.init); let f={(i:Int)->CGFloat in CGFloat(Double(q[i])!)}
    switch q[0]{
    case "t": c.restoreGState(); c.saveGState(); c.translateBy(x:960+f(2),y:540+f(3)); c.scaleBy(x:f(1),y:f(1)); c.translateBy(x:-960,y:-540)
    case "r": c.setFillColor(red:f(5)/255,green:f(6)/255,blue:f(7)/255,alpha:f(8)); c.fill(CGRect(x:f(1),y:f(2),width:f(3),height:f(4)))
    case "p": c.setFillColor(red:f(1)/255,green:f(2)/255,blue:f(3)/255,alpha:f(4)); c.beginPath(); var i=5; while i+1<q.count { let p=CGPoint(x:f(i),y:f(i+1)); if i==5 {c.move(to:p)} else {c.addLine(to:p)}; i+=2 }; c.closePath(); c.fillPath()
    case "i","s": guard let im=load(q[1]) else {continue}; c.saveGState(); c.setAlpha(f(6)); if q[0]=="s"{c.interpolationQuality = .medium}; let x=f(2),y=f(3),w=f(4),h=f(5); c.translateBy(x:x,y:y+h); c.scaleBy(x:1,y:-1); if q.count>7 && q[7]=="1"{c.translateBy(x:w,y:0); c.scaleBy(x:-1,y:1)}; c.draw(im,in:CGRect(x:0,y:0,width:w,height:h)); c.restoreGState()
    default: break } }
  c.restoreGState(); c.restoreGState() }
if A[3].hasSuffix("/"){                                                                  // stills: render cut.txt - folder/ n n n ...
  for a in A[4...]{ let c=CGContext(data:nil,width:W,height:H,bitsPerComponent:8,bytesPerRow:0,space:cs,bitmapInfo:CGImageAlphaInfo.premultipliedLast.rawValue)!; draw(c,blocks[Int(a)!]); let d=CGImageDestinationCreateWithURL(URL(fileURLWithPath:A[3]+a+".png") as CFURL,"public.png" as CFString,1,nil)!; CGImageDestinationAddImage(d,c.makeImage()!,nil); CGImageDestinationFinalize(d) }; exit(0) }
let out=URL(fileURLWithPath:A[3]); try? FileManager.default.removeItem(at:out); let wr=try! AVAssetWriter(outputURL:out,fileType:.mp4); wr.shouldOptimizeForNetworkUse=true
let vi=AVAssetWriterInput(mediaType:.video,outputSettings:[AVVideoCodecKey:AVVideoCodecType.h264,AVVideoWidthKey:W,AVVideoHeightKey:H,AVVideoColorPropertiesKey:[AVVideoColorPrimariesKey:AVVideoColorPrimaries_ITU_R_709_2,AVVideoTransferFunctionKey:AVVideoTransferFunction_ITU_R_709_2,AVVideoYCbCrMatrixKey:AVVideoYCbCrMatrix_ITU_R_709_2],AVVideoCompressionPropertiesKey:[AVVideoAverageBitRateKey:14_000_000,AVVideoExpectedSourceFrameRateKey:FPS,AVVideoMaxKeyFrameIntervalKey:120,AVVideoProfileLevelKey:AVVideoProfileLevelH264HighAutoLevel]])
vi.expectsMediaDataInRealTime=false; let ad=AVAssetWriterInputPixelBufferAdaptor(assetWriterInput:vi,sourcePixelBufferAttributes:[kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_32BGRA,kCVPixelBufferWidthKey as String:W,kCVPixelBufferHeightKey as String:H]); wr.add(vi)
let asset=AVURLAsset(url:URL(fileURLWithPath:A[2])); let rd=try! AVAssetReader(asset:asset); let tr=asset.tracks(withMediaType:.audio)[0]
let ro=AVAssetReaderTrackOutput(track:tr,outputSettings:[AVFormatIDKey:kAudioFormatLinearPCM,AVLinearPCMBitDepthKey:16,AVLinearPCMIsFloatKey:false,AVLinearPCMIsBigEndianKey:false,AVLinearPCMIsNonInterleaved:false]); rd.add(ro)
let ai=AVAssetWriterInput(mediaType:.audio,outputSettings:[AVFormatIDKey:kAudioFormatMPEG4AAC,AVSampleRateKey:44100,AVNumberOfChannelsKey:2,AVEncoderBitRateKey:192000]); ai.expectsMediaDataInRealTime=false; wr.add(ai)
rd.timeRange=CMTimeRange(start:CMTime(value:CMTimeValue(lo),timescale:60),duration:CMTime(value:CMTimeValue(hi-lo),timescale:60)); rd.startReading(); wr.startWriting(); wr.startSession(atSourceTime:.zero)
let g=DispatchGroup(); g.enter(); g.enter(); var k=lo
ai.requestMediaDataWhenReady(on:DispatchQueue(label:"a")){ while ai.isReadyForMoreMediaData { if let s=ro.copyNextSampleBuffer(){ if lo>0 { var o:CMSampleBuffer?; var t=CMSampleTimingInfo(duration:.invalid,presentationTimeStamp:CMTimeSubtract(CMSampleBufferGetPresentationTimeStamp(s),CMTime(value:CMTimeValue(lo),timescale:60)),decodeTimeStamp:.invalid); CMSampleBufferCreateCopyWithNewTiming(allocator:nil,sampleBuffer:s,sampleTimingEntryCount:1,sampleTimingArray:&t,sampleBufferOut:&o); ai.append(o!) } else {ai.append(s)} } else { ai.markAsFinished(); g.leave(); return } } }
DispatchQueue(label:"v").async {
  while k<hi { let m=min(12,hi-k); var pbs=[CVPixelBuffer](); for _ in 0..<m { var pb:CVPixelBuffer?; CVPixelBufferPoolCreatePixelBuffer(nil,ad.pixelBufferPool!,&pb); pbs.append(pb!) }; let base=k, bufs=pbs
    DispatchQueue.concurrentPerform(iterations:m){ j in autoreleasepool{ let b=bufs[j]; CVPixelBufferLockBaseAddress(b,[]); let c=CGContext(data:CVPixelBufferGetBaseAddress(b),width:W,height:H,bitsPerComponent:8,bytesPerRow:CVPixelBufferGetBytesPerRow(b),space:cs,bitmapInfo:CGImageAlphaInfo.premultipliedFirst.rawValue|CGBitmapInfo.byteOrder32Little.rawValue)!; draw(c,blocks[base+j]); CVPixelBufferUnlockBaseAddress(b,[]) } }
    for b in bufs { while !vi.isReadyForMoreMediaData { usleep(1000) }; if !ad.append(b,withPresentationTime:CMTime(value:CMTimeValue(k-lo),timescale:60)) { print("could not add picture",k,String(describing:wr.error)) }; k+=1 } }
  vi.markAsFinished(); g.leave() }
g.wait(); let d=DispatchSemaphore(value:0); wr.finishWriting{ d.signal() }; d.wait(); print(wr.status == .completed ? "wrote \(hi-lo) pictures" : "FAILED \(String(describing:wr.error))")
