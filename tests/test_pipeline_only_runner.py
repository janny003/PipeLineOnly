from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_pipeline_only_runner_has_no_agent_review_or_interview_gate():
    runner = (ROOT / "tools" / "pipeline_only_runner.py").read_text(encoding="utf-8")

    assert "generate_maintenance_report.py" in runner
    assert "ouroboros_review_loop.py" not in runner
    assert "FINAL_CONFIRM_Q" not in runner
    assert "INTERVIEW_Q" not in runner
    assert "[PIPELINE]" in runner


def test_gui_default_command_points_to_pipeline_only_tree():
    cpp = (ROOT / "OrobrosTestDlg.cpp").read_text(encoding="utf-8-sig")

    assert "C:\\\\Users\\\\yjs\\\\Desktop\\\\JAN\\\\PipeLineOnly" in cpp
    assert "pipeline_only_runner.py" in cpp
    assert "JAN_pipeline_only_report_ui.docx" in cpp
    assert "review-out-dir" not in cpp
    assert "OrobrosTest\\\\tools\\\\run_maintenance_with_review.py" not in cpp
