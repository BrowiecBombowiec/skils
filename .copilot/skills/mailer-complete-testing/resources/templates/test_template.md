# Testowy Template - Pełny Wzór

## Template: Component Test Class

```python
import pytest
from unittest.mock import Mock, patch
from mailer.{component} import {ClassName}

class Test{ClassName}:
    """Testy dla {ClassName}."""
    
    @pytest.fixture
    def setup(self):
        """Setup fixture dla komponentu."""
        # Initialize component with test configuration
        component = {ClassName}()
        return component
    
    # ========== HAPPY PATH TESTS ==========
    def test_success_scenario_1(self, setup):
        """Test głównego sценариusza."""
        # Arrange
        input_data = {...}
        
        # Act
        result = setup.method(input_data)
        
        # Assert
        assert result.success == True
    
    # ========== EDGE CASE TESTS ==========
    def test_edge_case_empty_input(self, setup):
        """Test z pustym inputem."""
        result = setup.method({})
        assert result.success == False
    
    def test_edge_case_none_input(self, setup):
        """Test z None inputem."""
        result = setup.method(None)
        assert result.success == False
    
    # ========== ERROR HANDLING TESTS ==========
    def test_error_handling_exception(self, setup):
        """Test obsługi wyjątku."""
        with pytest.raises(ExpectedException):
            setup.method(invalid_data)
    
    # ========== PARAMETRIZED TESTS ==========
    @pytest.mark.parametrize("input,expected", [
        ("value1", result1),
        ("value2", result2),
        ("value3", result3),
    ])
    def test_multiple_scenarios(self, setup, input, expected):
        """Test multiple scenarios."""
        result = setup.method(input)
        assert result == expected
```

## Template: Mock/Fixture Pattern

```python
@pytest.fixture
def mock_external_service():
    """Mock external dependency."""
    with patch('mailer.component.ExternalService') as mock:
        mock.return_value.call_method.return_value = {
            'status': 'success',
            'data': {'id': 123}
        }
        yield mock

def test_with_mock(mock_external_service):
    """Test z zmockowanym serwisem."""
    result = component.use_service()
    assert result.success == True
    mock_external_service.return_value.call_method.assert_called_once()
```

## Template: Flask Route Test

```python
@pytest.fixture
def client(app):
    """Test client dla Flask app."""
    return app.test_client()

def test_route_success(client):
    """Test GET route."""
    response = client.get('/route/path')
    assert response.status_code == 200

def test_route_post_with_data(client):
    """Test POST route."""
    response = client.post('/route/path', json={
        'key': 'value'
    })
    assert response.status_code == 201
```

---

Skopiuj i zaadaptuj do swoich potrzeb!
