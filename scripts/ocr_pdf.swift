// Scan a PDF page range with macOS Vision (zh-Hans + en-US).
// No third-party tools needed: PDFKit renders pages, Vision does OCR.
// Built by scripts/ocr_scan.sh; see that wrapper for usage.
import Foundation
import PDFKit
import Vision
import AppKit
import CoreGraphics

let args = CommandLine.arguments
guard args.count >= 3 else {
    print("usage: ocr_pdf <pdf> <startPage1based> <endPage1based>")
    exit(1)
}
let path = args[1]
let start = Int(args[2]) ?? 1
let end = Int(args[3]) ?? 1
guard let pdf = PDFDocument(url: URL(fileURLWithPath: path)) else {
    print("Cannot open PDF: \(path)")
    exit(1)
}
print("TOTAL_PAGES=\(pdf.pageCount)")
for i in (start - 1)..<min(end, pdf.pageCount) {
    guard let page = pdf.page(at: i) else { continue }
    let bounds = page.bounds(for: .mediaBox)
    let scale: CGFloat = 2.0
    let w = Int(bounds.width * scale), h = Int(bounds.height * scale)
    guard let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8,
                              bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(),
                              bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { continue }
    ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
    ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
    ctx.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: ctx)
    guard let cg = ctx.makeImage() else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.recognitionLanguages = ["zh-Hans", "en-US"]
    req.usesLanguageCorrection = true
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    do {
        try handler.perform([req])
    } catch {
        print("PAGE \(i + 1) OCR_ERR \(error)")
        continue
    }
    let lines = (req.results ?? []).compactMap { $0.topCandidates(1).first?.string }.joined(separator: "\n")
    print("=== PAGE \(i + 1) ===")
    print(lines)
}
