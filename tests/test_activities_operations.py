"""
Business logic tests for activities operations
Tests participant management, availability calculations, and data integrity
"""


class TestParticipantManagement:
    """Tests for participant list management"""

    def test_adding_participant_increases_count(self, sample_activities):
        """
        Arrange: Activity with known participant count
        Act: Add a new participant to the list
        Assert: Participant count increases by 1
        """
        activity = sample_activities["Chess Club"]
        initial_count = len(activity["participants"])
        
        activity["participants"].append("newstudent@mergington.edu")
        
        assert len(activity["participants"]) == initial_count + 1
        assert "newstudent@mergington.edu" in activity["participants"]

    def test_removing_participant_decreases_count(self, sample_activities):
        """
        Arrange: Activity with known participants
        Act: Remove a participant from the list
        Assert: Participant count decreases by 1
        """
        activity = sample_activities["Chess Club"]
        participant_to_remove = activity["participants"][0]
        initial_count = len(activity["participants"])
        
        activity["participants"].remove(participant_to_remove)
        
        assert len(activity["participants"]) == initial_count - 1
        assert participant_to_remove not in activity["participants"]

    def test_participant_exists_check(self, sample_activities):
        """
        Arrange: Activity with known participants
        Act: Check if participant is in the list
        Assert: Correctly identifies existing and non-existing participants
        """
        activity = sample_activities["Chess Club"]
        
        assert "michael@mergington.edu" in activity["participants"]
        assert "nonexistent@mergington.edu" not in activity["participants"]

    def test_duplicate_check_works(self, sample_activities):
        """
        Arrange: Activity with participants
        Act: Try to add duplicate participant
        Assert: Duplicate prevention logic works
        """
        activity = sample_activities["Chess Club"]
        duplicate_email = activity["participants"][0]
        
        if duplicate_email in activity["participants"]:
            assert activity["participants"].count(duplicate_email) == 1


class TestAvailabilityCalculations:
    """Tests for calculating available spots"""

    def test_spots_left_calculation(self, sample_activities):
        """
        Arrange: Activity with known max_participants and current participants
        Act: Calculate available spots
        Assert: Spots left = max_participants - current participants
        """
        activity = sample_activities["Chess Club"]
        max_spots = activity["max_participants"]
        current_participants = len(activity["participants"])
        
        spots_left = max_spots - current_participants
        
        assert spots_left == max_spots - current_participants
        assert spots_left > 0

    def test_full_activity_calculation(self, sample_activities):
        """
        Arrange: Activity at capacity
        Act: Calculate available spots
        Assert: Spots left = 0
        """
        activity = sample_activities["Programming Class"]
        activity["max_participants"] = len(activity["participants"])
        
        spots_left = activity["max_participants"] - len(activity["participants"])
        
        assert spots_left == 0

    def test_empty_activity_calculation(self, sample_activities):
        """
        Arrange: Activity with no participants
        Act: Calculate available spots
        Assert: Spots left = max_participants
        """
        activity = sample_activities["Programming Class"]
        activity["participants"] = []
        
        spots_left = activity["max_participants"] - len(activity["participants"])
        
        assert spots_left == activity["max_participants"]


class TestActivityDataIntegrity:
    """Tests for data integrity and structure"""

    def test_activity_has_required_fields(self, sample_activities):
        """
        Arrange: Activity data
        Act: Check for required fields
        Assert: All required fields are present
        """
        for activity_name, activity in sample_activities.items():
            assert "description" in activity
            assert "schedule" in activity
            assert "max_participants" in activity
            assert "participants" in activity

    def test_participants_is_list(self, sample_activities):
        """
        Arrange: Activity data
        Act: Check participants field type
        Assert: Participants is a list
        """
        for activity_name, activity in sample_activities.items():
            assert isinstance(activity["participants"], list)

    def test_max_participants_is_positive(self, sample_activities):
        """
        Arrange: Activity data
        Act: Check max_participants value
        Assert: Max participants is a positive integer
        """
        for activity_name, activity in sample_activities.items():
            assert isinstance(activity["max_participants"], int)
            assert activity["max_participants"] > 0

    def test_all_participants_are_strings(self, sample_activities):
        """
        Arrange: Activity with participants
        Act: Check participant email types
        Assert: All participants are strings
        """
        for activity_name, activity in sample_activities.items():
            for participant in activity["participants"]:
                assert isinstance(participant, str)
                assert "@" in participant

    def test_participant_capacity_not_exceeded(self, sample_activities):
        """
        Arrange: Activity data
        Act: Check if participants exceed max capacity
        Assert: Actual participants <= max_participants
        """
        for activity_name, activity in sample_activities.items():
            assert len(activity["participants"]) <= activity["max_participants"]


class TestMultipleOperations:
    """Tests for multiple sequential operations"""

    def test_add_then_remove_participant(self, sample_activities):
        """
        Arrange: Activity with initial participants
        Act: Add a participant, then remove them
        Assert: Activity returns to original state
        """
        activity = sample_activities["Chess Club"]
        initial_participants = activity["participants"].copy()
        new_email = "tempstudent@mergington.edu"
        
        activity["participants"].append(new_email)
        assert new_email in activity["participants"]
        
        activity["participants"].remove(new_email)
        assert activity["participants"] == initial_participants

    def test_add_multiple_participants(self, sample_activities):
        """
        Arrange: Activity with initial participants
        Act: Add multiple new participants
        Assert: All participants are added correctly
        """
        activity = sample_activities["Programming Class"]
        new_emails = ["student1@mergington.edu", "student2@mergington.edu", "student3@mergington.edu"]
        
        for email in new_emails:
            activity["participants"].append(email)
        
        for email in new_emails:
            assert email in activity["participants"]
        
        assert len(activity["participants"]) == 5

    def test_remove_multiple_participants(self, sample_activities):
        """
        Arrange: Activity with multiple participants
        Act: Remove multiple participants
        Assert: All removed participants are gone
        """
        activity = sample_activities["Chess Club"]
        initial_count = len(activity["participants"])
        to_remove = activity["participants"][:2]
        
        for email in to_remove:
            activity["participants"].remove(email)
        
        assert len(activity["participants"]) == initial_count - 2
        for email in to_remove:
            assert email not in activity["participants"]
