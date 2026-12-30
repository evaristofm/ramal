from datetime import date, datetime, timedelta

from app.scheduling import TZ, Appointment, free_slots

TUESDAY = date(2027, 1, 5)
SUNDAY = date(2027, 1, 3)
HOUR = timedelta(hours=1)


def at(hour: int, minute: int = 0) -> datetime:
    return datetime(2027, 1, 5, hour, minute, tzinfo=TZ)


def test_nao_oferece_horario_que_se_choca():
    slots = free_slots(TUESDAY, HOUR, [Appointment(at(10), at(11))])

    assert at(9) in slots
    assert at(9, 30) not in slots
    assert at(10, 30) not in slots
    assert at(11) in slots


def test_servico_precisa_terminar_antes_de_fechar():
    assert free_slots(TUESDAY, HOUR, [])[-1] == at(18)


def test_fechado_no_domingo():
    assert free_slots(SUNDAY, HOUR, []) == []