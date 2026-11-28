from tasktrack import remove_task_by_number
def test_remove_first_task():
    """Removing task 1 should remove the first task."""
# Arrange
    tasks = ["Study", "Exercise", "Read"]
    expected_task = "Study"
# Act
    removed_task = remove_task_by_number(tasks, 1)

 # Assert
    assert removed_task == expected_task
    assert tasks == ["Exercise", "Read"]

def test_remove_middle_task():
    """Removing task 2 should remove the middle task."""

    # Arrange
    tasks = ["Study", "Exercise", "Read"]
    expected_task = "Exercise"

    # Act
    removed_task = remove_task_by_number(tasks, 2)

    # Assert
    assert removed_task == expected_task
    assert tasks == ["Study", "Read"]

def test_remove_last_task():
    # Arrange
    tasks = ["Study", "Exercise", "Read"]
    expected_task = "Read"

    # Act
    removed_task = remove_task_by_number(tasks, 3)

    # Assert
    assert removed_task == expected_task
    assert tasks == ["Study", "Exercise"]

def test_remove_zero_is_invalid():
    # Arrange
    tasks = ["Study", "Exercise", "Read"]

    # Act
    removed_task = remove_task_by_number(tasks, 0)

    # Assert
    assert removed_task is None
    assert tasks == ["Study", "Exercise", "Read"]

def test_remove_too_large_number():
    # Arrange
    tasks = ["Study", "Exercise", "Read"]

    # Act
    removed_task = remove_task_by_number(tasks, 5)

    # Assert
    assert removed_task is None
    assert tasks == ["Study", "Exercise", "Read"]

def test_remove_from_empty_list():
    # Arrange
    tasks = []

    # Act
    removed_task = remove_task_by_number(tasks, 1)

    # Assert
    assert removed_task is None
    assert tasks == [] 