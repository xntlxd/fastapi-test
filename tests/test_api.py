import pytest


class TestAPI:
    """
    Create a separate class to group the test
    """

    def test_root(self, test_client):
        response = test_client.get("/")
        assert response.status_code == 200

        data = response.json()
        assert len(data) != 0

    @pytest.mark.parametrize("item_id, status_code", [[1, 200], [0, 400], ["a", 422]])
    def test_get_all_items(self, test_client, item_id, status_code):
        response = test_client.get(f"/items/{item_id}")
        assert response.status_code == status_code
