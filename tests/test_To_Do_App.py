import pytest

from To_Do_App import (
    add_task,
    delete_task,
    get_menu_choice,
    run_to_do_app,
    view_tasks,
)


def _set_inputs(monkeypatch, values):
    it = iter(values)
    monkeypatch.setattr("builtins.input", lambda _="": next(it))


@pytest.mark.parametrize("value, expected", [("1", 1), ("2", 2), ("3", 3), ("4", 4)])
def test_get_menu_choice_valid(monkeypatch, value, expected):
    _set_inputs(monkeypatch, [value])
    assert get_menu_choice() == expected


@pytest.mark.parametrize("value", ["", "abc", "0", "5", "-1"])
def test_get_menu_choice_invalid(monkeypatch, capsys, value):
    _set_inputs(monkeypatch, [value])
    assert get_menu_choice() is None
    assert "Menu option does not exist" in capsys.readouterr().out


def test_add_task_success(monkeypatch):
    tasks = []
    _set_inputs(monkeypatch, ["Buy milk"])
    add_task(tasks)
    assert tasks == ["Buy milk"]


@pytest.mark.parametrize("value", ["", "   "])
def test_add_task_empty(monkeypatch, capsys, value):
    tasks = []
    _set_inputs(monkeypatch, [value])
    add_task(tasks)
    assert tasks == []
    assert "Task cannot be empty" in capsys.readouterr().out


def test_view_tasks_empty(capsys):
    view_tasks([])
    assert "There are no tasks to view" in capsys.readouterr().out


def test_delete_task_empty(capsys):
    tasks = []
    delete_task(tasks)
    assert "There are no tasks to delete" in capsys.readouterr().out


def test_delete_task_non_numeric(monkeypatch, capsys):
    tasks = ["Task A"]
    _set_inputs(monkeypatch, ["abc"])
    delete_task(tasks)
    assert tasks == ["Task A"]
    assert "Invalid input" in capsys.readouterr().out


def test_delete_task_out_of_range(monkeypatch, capsys):
    tasks = ["Task A"]
    _set_inputs(monkeypatch, ["2"])
    delete_task(tasks)
    assert tasks == ["Task A"]
    assert "Task does not exist" in capsys.readouterr().out


def test_delete_task_success(monkeypatch):
    tasks = ["Task A", "Task B"]
    _set_inputs(monkeypatch, ["2"])
    delete_task(tasks)
    assert tasks == ["Task A"]


def test_run_to_do_app_quit(monkeypatch, capsys):
    _set_inputs(monkeypatch, ["4"])
    run_to_do_app()
    out = capsys.readouterr().out
    assert "Welcome to the To-Do App!" in out
    assert "Goodbye!" in out