from sqlalchemy.orm import Session

from src.database.models import ReservaDB

PRECIOS: dict[str, int] = {
    "VIP": 150_000,
    "General": 50_000,
}


class ReservasRepositorio:
    def __init__(self, db: Session):
        self.db = db

    def guardar_reserva(
        self, evento_id: str, cliente_email: str, zona: str, cantidad: int
    ) -> ReservaDB:
        reserva = ReservaDB(
            evento_id=evento_id,
            cliente_email=cliente_email,
            zona=zona,
            cantidad=cantidad,
        )
        self.db.add(reserva)
        self.db.flush()
        return reserva

    def calcular_total_evento(self, evento_id: str) -> int:
        reservas = (
            self.db.query(ReservaDB)
            .filter(ReservaDB.evento_id == evento_id)
            .all()
        )
        return sum(r.cantidad * PRECIOS[r.zona] for r in reservas)
