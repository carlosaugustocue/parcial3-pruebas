import pytest
import httpx

API_URL = "http://localhost:8002"


@pytest.mark.system
def test_flujo_reserva_y_total_recaudado():
    with httpx.Client() as client:
        respuesta_post = client.post(
            f"{API_URL}/reservas/sistema-evento-xyz",
            json={
                "cliente_email": "sistema@test.com",
                "zona": "General",
                "cantidad": 3,
            },
        )
        assert respuesta_post.status_code == 201

        respuesta_get = client.get(f"{API_URL}/reservas/sistema-evento-xyz/resumen")
        assert respuesta_get.status_code == 200

        data = respuesta_get.json()
        
        assert data["total_recaudado"] == 150_000
