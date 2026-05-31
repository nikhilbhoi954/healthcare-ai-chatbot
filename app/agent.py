def check_available_slots():
    
    return {
        "department": "Cardiology",
        "available_slots": [
            "10:00 AM",
            "02:00 PM",
            "04:00 PM"
        ]
    }


def route_question(question):

    keywords = [
        "appointment",
        "book",
        "schedule"
    ]

    for keyword in keywords:

        if keyword in question.lower():

            return check_available_slots()

    return None