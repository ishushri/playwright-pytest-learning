import pytest
from system_api import SystemController

@pytest.fixture
def controller_client():
    # Setup
    controller = SystemController(ip="192.168.1.10")
    controller.connect()
    
    yield controller  # Hand over to the test
    
    # Teardown
    controller.disconnect()

def test_system_reboot(controller_client):
    # Write your test code here!
    # Hint: Call the reboot method on controller_client and assert that it returns True.
    contr = controller_client
    contr.reboot()
    assert contr.connect() == True