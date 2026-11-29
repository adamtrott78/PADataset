from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[1]

def test_dashboard_reads_completed_osr_results_and_displays_unknown_f1():
    s=(ROOT/"scripts/mth602_robustness_local_dashboard.py").read_text()
    assert "def osr_results(final_only=False)" in s
    assert 'readj(od/"osr_complete.json")' in s
    assert 'readj(od/"result.json")' in s
    assert "OSR RESULTS" in s
    assert "DQNG-UF1" in s
    assert "IDS-UF1" in s
    assert "VMAX-UF1" in s
    assert "unknown_f1" in s
    assert "completed directions=" in s
    assert "mean U-F1" in s

def test_dashboard_python_syntax():
    subprocess.run(["python3","-m","py_compile",str(ROOT/"scripts/mth602_robustness_local_dashboard.py")],check=True)


def test_dashboard_merges_accepted_earlier_rows_and_declares_reuse():
    import importlib.util
    p=ROOT/"scripts/mth602_robustness_local_dashboard.py"
    spec=importlib.util.spec_from_file_location("mth602_dashboard_accounting",p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)

    rows=[
        {"rn":"mth602_robust_PA1_PA2_p01_t00","pair":"PA1-PA2","p":1,"t":0,"status":"SUCCESS"},
        {"rn":"mth602_final_robust_PA1_PA2_p03_t00","pair":"PA1-PA2","p":3,"t":0,"status":"SUCCESS"},
    ]
    accepted={("PA1-PA2",1,0)}
    merged={(r["pair"],r["p"],r["t"]):r for r in m.campaign_display_rows(rows,accepted)}
    assert ("PA1-PA2",1,0) in merged
    assert ("PA1-PA2",3,0) in merged

    reused=m.declared_reuse_cells()
    assert ("PA1-PA2",0,0) in reused
    assert ("PA1-PA2",0,1) in reused
    assert ("PA1-PA3",0,1) in reused


def test_osr_completed_cells_prefers_completion_metadata(tmp_path, monkeypatch):
    import importlib.util, json
    p=ROOT/"scripts/mth602_robustness_local_dashboard.py"
    spec=importlib.util.spec_from_file_location("mth602_dashboard_completion_meta",p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    monkeypatch.setattr(m,"ROOT",tmp_path)
    od=tmp_path/"osr"/"legacy-name-that-does-not-encode-cell"
    od.mkdir(parents=True)
    (od/"osr_complete.json").write_text(json.dumps({
        "status":"SUCCESS","canonical_pair":"PA1-PA2","partition_seed":2,"training_seed":0
    }))
    assert ("PA1-PA2",2,0) in m.osr_completed_cells()
