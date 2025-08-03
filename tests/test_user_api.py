def test_user_api(api_user_service):
    user = api_user_service.get_user(1)
    assert user.id == 1
    assert "@" in user.email