import pytest

from src.database.models import ReservaDB


@pytest.mark.integration
def test_crear_reserva_persiste_en_bd(client_con_bd, db_session):
    payload = {
        "cliente_email": "test@gmail.com",
        "zona": "VIP",
        "cantidad": 2,
    }

    respuesta = client_con_bd.post("/reservas/concierto-2026", json=payload)

    assert respuesta.status_code == 201

    reserva = db_session.query(ReservaDB).filter_by(evento_id="concierto-2026").first()
    assert reserva is not None
    assert reserva.cliente_email == "test@gmail.com"
