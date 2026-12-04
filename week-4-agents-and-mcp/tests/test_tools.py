import pytest
from agri_agent.tools import calculate_water_need, save_advisory_note

def test_water_calculation():
    result=calculate_water_need(2,25)
    assert result["water_volume_m3"] == 500
    assert result["water_volume_litres"] == 500000

def test_invalid_area_rejected():
    with pytest.raises(ValueError):
        calculate_water_need(-1,25)

def test_save_requires_confirmation(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENT_OUTPUT_DIR",str(tmp_path))
    result=save_advisory_note("note.txt","hello",confirmed=False)
    assert result["status"] == "confirmation_required"
    assert not (tmp_path / "note.txt").exists()

def test_path_escape_rejected(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENT_OUTPUT_DIR",str(tmp_path))
    with pytest.raises(ValueError):
        save_advisory_note("../../escape.txt","unsafe",confirmed=True)
    assert not (tmp_path.parent / "escape.txt").exists()

def test_confirmed_note_is_saved(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENT_OUTPUT_DIR",str(tmp_path))
    result=save_advisory_note("note.txt","safe note",confirmed=True)
    assert result["status"] == "saved"
    assert (tmp_path / "note.txt").read_text(encoding="utf-8") == "safe note"
