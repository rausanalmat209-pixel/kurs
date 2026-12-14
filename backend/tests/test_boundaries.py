from typing import Any

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.main import app
from app.schemas.university import UniversityCreate, UniversityUpdate

client = TestClient(app)

BASE_GAME_PAYLOAD: dict[str, Any] = {
    "user_id": 1,
    "task_name": "FastAPI негіздері",
    "correct_answers": 5,
    "total_questions": 10,
}


@pytest.mark.parametrize(
    ("overrides", "expected_field"),
    [
        ({"user_id": 0}, "user_id"),
        ({"user_id": -1}, "user_id"),
        ({"task_name": "a"}, "task_name"),
        ({"task_name": "a" * 151}, "task_name"),
        ({"correct_answers": -1}, "correct_answers"),
        ({"correct_answers": 101}, "correct_answers"),
        ({"total_questions": 0}, "total_questions"),
        ({"total_questions": 101}, "total_questions"),
    ],
    ids=[
        "user_id_below_min_0",
        "user_id_negative_-1",
        "task_name_below_min_len_1",
        "task_name_above_max_len_151",
        "correct_answers_below_min_-1",
        "correct_answers_above_max_101",
        "total_questions_below_min_0",
        "total_questions_above_max_101",
    ],
)
def test_game_submit_out_of_bounds_returns_422(
    overrides: dict[str, Any],
    expected_field: str,
) -> None:
    payload = {**BASE_GAME_PAYLOAD, **overrides}
    response = client.post("/api/v1/game/submit", json=payload)
    assert response.status_code == 422
    detail = response.json()["detail"]
    assert detail[0]["loc"][-1] == expected_field


@pytest.mark.parametrize(
    "overrides",
    [
        {"user_id": 1},
        {"task_name": "ab"},
        {"task_name": "a" * 150},
        {"correct_answers": 0, "total_questions": 1},
        {"correct_answers": 100, "total_questions": 100},
    ],
    ids=[
        "user_id_at_min_1",
        "task_name_at_min_len_2",
        "task_name_at_max_len_150",
        "correct_0_and_total_1_at_min",
        "correct_100_and_total_100_at_max",
    ],
)
def test_game_submit_exact_bounds_returns_200(overrides: dict[str, Any]) -> None:
    payload = {**BASE_GAME_PAYLOAD, **overrides}
    response = client.post("/api/v1/game/submit", json=payload)
    assert response.status_code == 200


@pytest.mark.parametrize(
    ("overrides", "expected_field"),
    [
        ({"name": "a"}, "name"),
        ({"name": "a" * 201}, "name"),
        ({"description": "a" * 1001}, "description"),
        ({"city": "a"}, "city"),
        ({"city": "a" * 101}, "city"),
    ],
    ids=[
        "university_name_below_min_len_1",
        "university_name_above_max_len_201",
        "university_description_above_max_len_1001",
        "university_city_below_min_len_1",
        "university_city_above_max_len_101",
    ],
)
def test_university_create_out_of_bounds_raises_validation_error(
    overrides: dict[str, Any],
    expected_field: str,
) -> None:
    payload: dict[str, Any] = {
        "name": "ENU",
        "description": "Ұлттық университет",
        "city": "Астана",
        **overrides,
    }
    with pytest.raises(ValidationError) as exc_info:
        UniversityCreate(**payload)
    errors = exc_info.value.errors()
    assert errors[0]["loc"][-1] == expected_field


@pytest.mark.parametrize(
    "overrides",
    [
        {"name": "ab", "city": "ab", "description": None},
        {"name": "a" * 200, "city": "a" * 100, "description": "a" * 1000},
        {"description": ""},
    ],
    ids=[
        "university_min_lengths_and_none_description",
        "university_max_lengths",
        "university_empty_description",
    ],
)
def test_university_create_exact_bounds_succeeds(overrides: dict[str, Any]) -> None:
    payload: dict[str, Any] = {
        "name": "ENU",
        "description": "Ұлттық университет",
        "city": "Астана",
        **overrides,
    }
    schema = UniversityCreate(**payload)
    assert schema.name == payload["name"]
    assert schema.city == payload["city"]


@pytest.mark.parametrize(
    ("overrides", "expected_field"),
    [
        ({"name": "a"}, "name"),
        ({"name": "a" * 201}, "name"),
        ({"description": "a" * 1001}, "description"),
        ({"city": "a"}, "city"),
        ({"city": "a" * 101}, "city"),
    ],
    ids=[
        "update_name_below_min_len_1",
        "update_name_above_max_len_201",
        "update_description_above_max_len_1001",
        "update_city_below_min_len_1",
        "update_city_above_max_len_101",
    ],
)
def test_university_update_out_of_bounds_raises_validation_error(
    overrides: dict[str, Any],
    expected_field: str,
) -> None:
    with pytest.raises(ValidationError) as exc_info:
        UniversityUpdate(**overrides)
    errors = exc_info.value.errors()
    assert errors[0]["loc"][-1] == expected_field


@pytest.mark.parametrize(
    "overrides",
    [
        {},
        {"name": "ab", "city": "ab"},
        {"name": "a" * 200, "description": "a" * 1000, "city": "a" * 100},
    ],
    ids=[
        "update_all_omitted",
        "update_min_lengths",
        "update_max_lengths",
    ],
)
def test_university_update_exact_bounds_succeeds(overrides: dict[str, Any]) -> None:
    schema = UniversityUpdate(**overrides)
    assert isinstance(schema, UniversityUpdate)
