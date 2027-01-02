from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

TZ = ZoneInfo("America/Sao_Paulo")
OPENING = time(9)
CLOSING = time(19)
CLOSED_WEEKDAYS = {6, 0}  # domingo e segunda (segunda = 0)
STEP = timedelta(minutes=30)


@dataclass(frozen=True)
class Appointment:
    start: datetime
    end: datetime


def free_slots(
    day: date, duration: timedelta, booked: list[Appointment], now: datetime
) -> list[datetime]:
    if day.weekday() in CLOSED_WEEKDAYS:
        return []
    

    slots = []
    start = datetime.combine(day, OPENING, tzinfo=TZ)
    closing = datetime.combine(day, CLOSING, tzinfo=TZ)

    while start + duration <= closing:
        end = start + duration
        if start > now and not any(start < appointment.end and appointment.start < end for appointment in booked):
            slots.append(start)
        start += STEP

    return slots