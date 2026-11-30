param(
    [string]$DocxPath = "C:\Users\abdil\.gemini\antigravity\scratch\opendota-hero-analytics\laporan_uts.docx",
    [string]$PdfPath  = "C:\Users\abdil\.gemini\antigravity\scratch\opendota-hero-analytics\laporan_uts.pdf"
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path $DocxPath)) {
    throw "File DOCX tidak ditemukan: $DocxPath"
}

$word = $null
$doc = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0  # wdAlertsNone

    $doc = $word.Documents.Open($DocxPath)

    # Perbarui seluruh field dinamis (SEQ Gambar, SEQ Tabel, PAGE, TOC, LOF, LOT)
    $doc.Fields.Update() | Out-Null
    foreach ($toc in $doc.TablesOfContents) {
        $toc.Update()
    }
    foreach ($tof in $doc.TablesOfFigures) {
        $tof.Update()
    }
    # Update kedua kali agar nomor halaman TOC sinkron pasca repagination
    $doc.Repaginate()
    foreach ($toc in $doc.TablesOfContents) {
        $toc.Update()
    }
    foreach ($tof in $doc.TablesOfFigures) {
        $tof.Update()
    }

    # Simpan kembali DOCX agar TOC & nomor halaman tersimpan langsung di .docx
    $doc.Save()

    # Ekspor ke PDF kualitas tinggi (wdExportFormatPDF = 17)
    $doc.ExportAsFixedFormat(
        $PdfPath,
        17,     # wdExportFormatPDF
        $false, # OpenAfterExport
        0,      # wdExportOptimizeForPrint
        0,      # wdExportAllDocument
        1,
        1,
        0,      # wdExportDocumentContent
        $true,  # IncludeDocProps
        $true,  # KeepIRM
        1       # wdExportCreateHeadingBookmarks
    )

    $pageCount = $doc.ComputeStatistics(2) # wdStatisticPages
    Write-Output "SUCCESS: Updated TOC/LOF/LOT, saved DOCX, and exported PDF ($pageCount pages) to $PdfPath"
}
finally {
    if ($doc -ne $null) {
        $doc.Close([ref]$false)
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null
    }
    if ($word -ne $null) {
        $word.Quit()
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
