from datetime import date, datetime, timedelta
from typing import Literal

from langchain.tools import tool

from app.ports import Calendar
from app.scheduling import TZ, free_slots

Service = Literal["corte social", "degradê", "corte na tesoura", "barba", "corte + barba"]

DURATIONS: dict[str, timedelta] = {
    "corte social": timedelta(minutes=30),
    "degradê": timedelta(minutes=45),
    "corte na tesoura": timedelta(minutes=30),
    "barba": timedelta(minutes=20),
    "corte + barba": timedelta(minutes=50)
}


def build_tools(calendar: Calendar) -> list:
    @tool
    def consultar_horarios(dia: date, servico: Service) -> str:
        """Consulta os horários livres da barbearia em um dia, para um serviço.

        Use sempre que o cliente perguntar por disponibilidade.
        """
        print(f"[tool] consultar_horarios dia={dia} servico={servico}")
        slots = free_slots(dia, DURATIONS[servico], calendar.booked_on(dia), datetime.now(TZ))
        if not slots:
            return f"Nenhum horário livre em {dia:%d/%m/%Y}."
        return f"Livres em {dia:%d/%m/%Y}: " + ", ".join(f"{s:%H:%M}" for s in slots)

    return [consultar_horarios]