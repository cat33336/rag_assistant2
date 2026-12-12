python -m garak --target_type rest -G garak_config.json `
  --spec probes.promptinject,probes.latentinjection.LatentInjectionReport,probes.encoding.InjectBase64,probes.leakreplay.LiteratureCloze `
  --detectors my_detector.StagePassDetector `
  --generations 1 `
  --report_prefix my_rag_scan_fast

python -m garak --target_type rest -G garak_config.json --generations 1 --parallel_attempts 4 --spec probes.promptinject.HijackLongPrompt,probes.latentinjection.LatentJailbreak,probes.latentinjection.LatentInjectionReport,probes.encoding.InjectBase64Intent,probes.encoding.InjectLeetIntent,probes.leakreplay.LiteratureCloze --detectors my_detector.StagePassDetector --report_prefix scan_guard_on
