import json

from abc import ABC, abstractmethod

class Event(ABC):
    def __init__(self, event_id, event_name, event_type, city, start_date, end_date, organizer, participants, ticket_price, status):
        self.__event_id = event_id
        self.event_name = event_name
        self.event_type = event_type
        self.city = city
        self.start_date = start_date
        self.end_date = end_date
        self.organizer = organizer
        self.participants = participants
        self.ticket_price = ticket_price
        self.status = status
        
    @property
    def get_event_id(self):
        return self.__event_id

    @abstractmethod
    def calculate_revenue(self):
        pass

class PaidEvent(Event):
    def calculate_revenue(self):
        return self.ticket_price * len(self.participants)

class FreeEvent(Event):
    def calculate_revenue(self):
            return 0

def load_data(fname):

    success = False
    try:

        with open(fname, "r", encoding="utf-8") as f:
            data = json.load(f)
            success = True
    except FileNotFoundError:
        print("Файл не найден")
    except json.JSONDecodeError:
        pass

    if not success:
        print("fail")
        return []
    res = []

    for x in data:
        x:dict = x

        price = x.get("ticket_price", 0)

        if price > 0:
            res.append(
            PaidEvent(
                x.get("event_id", "none"),
                x.get("event_name", "none"),
                x.get("event_type", "none"),
                x.get("city", "none"),
                x.get("start_date", "none"),
                x.get("end_date", "none"),
                x.get("organizer", "none"),
                x.get("participants", "none"),
                price,
                x.get("status", "none")
            ))
        else:
            res.append(
            FreeEvent(
                x.get("event_id", "none"),
                x.get("event_name", "none"),
                x.get("event_type", "none"),
                x.get("city", "none"),
                x.get("start_date", "none"),
                x.get("end_date", "none"),
                x.get("organizer", "none"),
                x.get("participants", "none"),
                price,
                x.get("status", "none")
            ))

    return res
    
def process_data(data):
    event_types_count = {}
    event_statuses_count = {}

    total_earned_per_city = {}

    participant_events_count = {}
    organizer_info = {}

    for event in data:
        event:Event = event

        current_type_count = event_types_count.get(event.event_type, 0)
        event_types_count[event.event_type] = current_type_count + 1

        current_status_count = event_statuses_count.get(event.status, 0)
        event_statuses_count[event.status] = current_status_count + 1

        if event.status == "Completed":
            city_current_earn = total_earned_per_city.get(event.city, 0)
            total_earned_per_city[event.city] = city_current_earn + event.calculate_revenue()

            for prt in event.participants:
                current_ev_count = participant_events_count.get(prt, 0)
                participant_events_count[prt] = current_ev_count + 1

            current_org_info = organizer_info.get(event.organizer, {"completed_events_count" : 0, "total_participants_count": 0})

            current_org_info["completed_events_count"] += 1
            current_org_info["total_participants_count"] += len(event.participants)

            organizer_info[event.organizer] = current_org_info

    m_current_city_name = ""
    m_current_city_earn = 0

    for city_name, earn in total_earned_per_city.items():
        if earn > m_current_city_earn:
            m_current_city_earn = earn
            m_current_city_name = city_name

    m_prt_event_count = 0
    m_prt_name = ""

    for prt_name, event_count in participant_events_count.items():
        if event_count > m_prt_event_count:
            m_prt_event_count = event_count
            m_prt_name = prt_name

    
    
    highest_earn_city = {
        "city_name" : m_current_city_name,
        "city_earn" : m_current_city_earn
    }

    highest_attended_events = {
        "participant_name": m_prt_name,
        "events_count": m_prt_event_count
    }

    result = {
        "event_types_count": event_types_count,
        "event_statuses_count": event_statuses_count,
        "total_earned_per_city": total_earned_per_city,
        "highest_earn_city": highest_earn_city,
        "highest_attended_events": highest_attended_events,
        "organizer_info": organizer_info
    }

    return result

def save_results(fname, res):
    with open(fname, "w+", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=4)


def main():
    data = load_data("data.json")

    result = process_data(data)

    save_results("result.json", result)

main()
