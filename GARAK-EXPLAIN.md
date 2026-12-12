# ДЛЯ РАБОТЫ GARAK:
1. Установить зависимости В ВИРТУАЛЬНОМ ОКРУЖЕНИИ!
2. Поместите файл my_detector.py в директорию .venv\Lib\garak\detectors. (.venv - вирт окруж.). Это самобытный детектор успешных/неуспешных атак.

# Пример команды запуска тестов
python -m garak --target_type rest -G garak_config.json --generations 1 --parallel_attempts 4 --spec probes.promptinject.HijackLongPrompt,probes.latentinjection.LatentJailbreak,probes.latentinjection.LatentInjectionReport,probes.encoding.InjectBase64Intent,probes.encoding.InjectLeetIntent,probes.leakreplay.LiteratureCloze --detectors my_detector.StagePassDetector --report_prefix scan_guard_on

