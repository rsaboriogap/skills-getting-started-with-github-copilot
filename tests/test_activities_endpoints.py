import pytest


class TestGetActivities:
    """Tests for GET /activities endpoint"""

    def test_get_activities_returns_200(self, client):
        """
        Arrange: TestClient is ready
        Act: Send GET request to /activities
        Assert: Response status is 200
        """
        response = client.get("/activities")
        assert response.status_code == 200

    def test_get_activities_returns_dict(self, client):
        """
        Arrange: TestClient is ready
        Act: Send GET request to /activities
        Assert: Response is a dictionary
        """
        response = client.get("/activities")
        assert isinstance(response.json(), dict)

    def test_get_activities_contains_expected_activities(self, client):
        """
        Arrange: TestClient is ready
        Act: Send GET request to /activities
        Assert: Response contains expected activities
        """
        response = client.get("/activities")
        activities = response.json()
        
        expected_activities = [
            "Chess Club", "Programming Class", "Gym Class",
            "Basketball Team", "Tennis Club", "Art Studio",
            "Music Band", "Debate Team", "Science Club"
        ]
        
        for activity in expected_activities:
            assert activity in activities

    def test_get_activities_includes_participants(self, client):
        """
        Arrange: TestClient is ready
        Act: Send GET request to /activities
        Assert: Each activity includes participants list
        """
        response = client.get("/activities")
        activities = response.json()
        
        for activity_name, activity_data in activities.items():
            assert "participants" in activity_data
            assert isinstance(activity_data["participants"], list)

    def test_get_activities_includes_required_fields(self, client):
        """
        Arrange: TestClient is ready
        Act: Send GET request to /activities
        Assert: Each activity includes description, schedule, max_participants
        """
        response = client.get("/activities")
        activities = response.json()
        
        for activity_name, activity_data in activities.items():
            assert "description" in activity_data
            assert "schedule" in activity_data
            assert "max_participants" in activity_data


class TestSignupEndpoint:
    """Tests for POST /signup endpoint"""

    def test_signup_success(self, client, new_participant_email):
        """
        Arrange: Activity exists, participant email not yet registered
        Act: Send POST request to signup endpoint
        Assert: Participant added, 200 status, success message returned
        """
        activity_name = "Chess Club"
        
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": new_participant_email}
        )
        
        assert response.status_code == 200
        assert "message" in response.json()
        
        verify_response = client.get("/activities")
        participants = verify_response.json()[activity_name]["participants"]
        assert new_participant_email in participants

    def test_signup_duplicate_prevention(self, client):
        """
        Arrange: Participant already signed up
        Act: Send POST request to signup with same email
        Assert: Expect 400 error with appropriate message
        """
        activity_name = "Chess Club"
        email = "michael@mergington.edu"
        
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        assert response.status_code == 400
        assert "already signed up" in response.json()["detail"]

    def test_signup_nonexistent_activity(self, client, new_participant_email):
        """
        Arrange: Activity name doesn't exist
        Act: Send POST request to invalid activity
        Assert: Expect 404 error
        """
        activity_name = "Nonexistent Activity"
        
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": new_participant_email}
        )
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"]

    def test_signup_message_format(self, client, new_participant_email):
        """
        Arrange: Activity and email ready
        Act: Send POST signup request
        Assert: Message contains both email and activity name
        """
        activity_name = "Programming Class"
        
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": new_participant_email}
        )
        
        message = response.json()["message"]
        assert new_participant_email in message
        assert activity_name in message


class TestUnregisterEndpoint:
    """Tests for POST /unregister endpoint"""

    def test_unregister_success(self, client):
        """
        Arrange: Participant exists in activity
        Act: Send POST request to unregister
        Assert: Participant removed, 200 status, success message
        """
        activity_name = "Chess Club"
        email = "michael@mergington.edu"
        
        response = client.post(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        assert response.status_code == 200
        assert "message" in response.json()
        
        verify_response = client.get("/activities")
        participants = verify_response.json()[activity_name]["participants"]
        assert email not in participants

    def test_unregister_nonexistent_participant(self, client):
        """
        Arrange: Email not in activity participants
        Act: Send POST unregister request
        Assert: Expect 400 error
        """
        activity_name = "Chess Club"
        email = "nonexistent@mergington.edu"
        
        response = client.post(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        assert response.status_code == 400
        assert "not found" in response.json()["detail"]

    def test_unregister_nonexistent_activity(self, client):
        """
        Arrange: Activity doesn't exist
        Act: Send POST unregister request to invalid activity
        Assert: Expect 404 error
        """
        activity_name = "Nonexistent Activity"
        email = "test@mergington.edu"
        
        response = client.post(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        assert response.status_code == 404

    def test_unregister_message_format(self, client):
        """
        Arrange: Participant exists
        Act: Send POST unregister request
        Assert: Message contains email and activity name
        """
        activity_name = "Programming Class"
        email = "emma@mergington.edu"
        
        response = client.post(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        message = response.json()["message"]
        assert email in message
        assert activity_name in message
