import pytest
from tasktrack import load_tasks, remove_task_by_number, save_tasks
@pytest.fixture
def sample_tasks():
    return ["Study", "Exercise", "Shop"]

def test_remove_first_task(sample_tasks):
    """Removing task 1 should remove the first task."""
# Arrange
    tasks = sample_tasks
    expected_task = "Study"
# Act
    removed_task = remove_task_by_number(tasks, 1)

 # Assert
    assert removed_task == expected_task
    assert tasks == ["Exercise", "Shop"]

def test_remove_middle_task(sample_tasks):
    """Removing task 2 should remove the middle task."""

    # Arrange
    tasks = sample_tasks 
    expected_task = "Exercise"

    # Act
    removed_task = remove_task_by_number(tasks, 2)

    # Assert
    assert removed_task == expected_task
    assert tasks == ["Study", "Shop"]

def test_remove_last_task(sample_tasks):
    # Arrange
    tasks = sample_tasks
    expected_task = "Shop"

    # Act
    removed_task = remove_task_by_number(tasks, 3)

    # Assert
    assert removed_task == expected_task
    assert tasks == ["Study", "Exercise"]

@pytest.mark.parametrize(
    "task_number",
    [0, -1, 10],
    ids=["zero", "negative_number", "number_too_large"],
)
def test_invalid_task_numbers_return_none(task_number):
    # Arrange
    tasks = ["Study", "Exercise", "Shop"]

    # Act
    result = remove_task_by_number(tasks, task_number)

    # Assert
    assert result is None
    assert tasks == ["Study", "Exercise", "Shop"]


def test_remove_from_empty_list():
    # Arrange
    tasks = []

    # Act
    removed_task = remove_task_by_number(tasks, 1)

    # Assert
    assert removed_task is None
    assert tasks == [] 

def test_save_tasks_writes_all_tasks(tmp_path):
    # Arrange
    test_file = tmp_path / "tasks.txt"
    tasks = ["Study", "Exercise", "Shop"]
    expected_text = "Study\nExercise\nShop\n"

    # Act
    save_tasks(tasks, test_file)

    # Assert
    assert test_file.read_text() == expected_text

def test_load_tasks_reads_all_tasks(tmp_path):
    # Arrange
    test_file = tmp_path / "tasks.txt"
    test_file.write_text("Study\nExercise\nShop\n")
    expected_tasks = ["Study", "Exercise", "Shop"]

    # Act
    result = load_tasks(test_file)

    # Assert
    assert result == expected_tasks

def test_load_tasks_ignores_blank_lines(tmp_path):
    # Arrange
    test_file = tmp_path / "tasks.txt"
    test_file.write_text("Study\n\nExercise\n\nShop\n")
    expected_tasks = ["Study", "Exercise", "Shop"]

    # Act
    result = load_tasks(test_file)

    # Assert
    assert result == expected_tasks

def test_load_tasks_returns_empty_list_when_file_missing(tmp_path):
    # Arrange
    test_file = tmp_path / "missing_tasks.txt"

    # Act
    result = load_tasks(test_file)

    # Assert
    assert result == []

def test_save_and_load_tasks_round_trip(tmp_path):
    # Arrange
    test_file = tmp_path / "tasks.txt"
    tasks = ["Study", "Exercise", "Shop"]

    # Act
    save_tasks(tasks, test_file)
    result = load_tasks(test_file)

    # Assert
    assert result == tasks