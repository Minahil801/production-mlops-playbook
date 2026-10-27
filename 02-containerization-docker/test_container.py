# =============================================================================
# test_container.py
# PURPOSE: Automated integration test to verify the container's health probe
#          and ML prediction endpoint from the host machine.
# =============================================================================

import sys
import time
import httpx


API_BASE_URL = "http://localhost:8000"


def test_health():
    url = f"{API_BASE_URL}/health"
    print(f"📡 Testing GET {url} ...")
    try:
        response = httpx.get(url, timeout=5.0)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert data.get("status") == "healthy", f"Unhealthy status: {data}"
        print(f"✅ Healthcheck PASSED: {data}")
    except Exception as e:
        print(f"❌ Healthcheck FAILED: {e}")
        return False
    return True


def test_predict():
    url = f"{API_BASE_URL}/predict"
    payload = {"features": [1.2, -0.5, 3.1, 0.0, 2.7]}
    print(f"\n📡 Testing POST {url} with features {payload['features']} ...")
    try:
        response = httpx.post(url, json=payload, timeout=5.0)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert "predicted_class" in data, f"Missing 'predicted_class': {data}"
        assert "probability" in data, f"Missing 'probability': {data}"
        print(f"✅ Prediction PASSED: Class={data['predicted_class']}, Probability={data['probability']:.4f}")
    except Exception as e:
        print(f"❌ Prediction FAILED: {e}")
        return False
    return True


def main():
    print("=" * 60)
    print(" 🧪 Running Automated ML Container Verification Tests")
    print("=" * 60)

    health_ok = test_health()
    if not health_ok:
        print("\n❌ Container is not healthy or unreachable at http://localhost:8000")
        sys.exit(1)

    predict_ok = test_predict()
    if not predict_ok:
        print("\n❌ Prediction endpoint test failed.")
        sys.exit(1)

    print("\n🎉 All container integration tests PASSED!")
    print("=" * 60)


if __name__ == "__main__":
    main()
