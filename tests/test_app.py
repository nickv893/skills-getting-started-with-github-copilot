from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)


def test_get_activities_returns_all_activities():
    response = client.get("/activities")

    assert response.status_code == 200
    activities = response.json()
    assert isinstance(activities, dict)
    assert "Chess Club" in activities
    assert "Programming Class" in activities
    assert "Gym Class" in activities


def test_signup_for_activity_success():
    email = "test_signup_success@mergington.edu"
    response = client.post(
        "/activities/Chess%20Club/signup?email=test_signup_success%40mergington.edu"
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": f"Signed up {email} for Chess Club"
    }


def test_signup_for_activity_duplicate_email_returns_400():
    email = "test_signup_duplicate@mergington.edu"
    signup_url = f"/activities/Chess%20Club/signup?email={email}"

    first_response = client.post(signup_url)
    assert first_response.status_code == 200

    second_response = client.post(signup_url)
    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Student already signed up for this activity"


def test_remove_participant_from_activity():
    email = "test_remove_participant@mergington.edu"
    signup_url = f"/activities/Programming%20Class/signup?email={email}"
    remove_url = f"/activities/Programming%20Class/participants?email={email}"

    signup_response = client.post(signup_url)
    assert signup_response.status_code == 200

    delete_response = client.delete(remove_url)
    assert delete_response.status_code == 200
    assert delete_response.json() == {
        "message": f"Removed {email} from Programming Class"
    }


def test_remove_nonexistent_participant_returns_404():
    email = "nonexistent_participant@mergington.edu"
    response = client.delete(
        f"/activities/Gym%20Class/participants?email={email}"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found"
