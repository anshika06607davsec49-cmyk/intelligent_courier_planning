# SAMPLE PARCEL DATA

parcels = [
    {
        "id": "P101",
        "weight": 5,
        "value": 100,
        "priority": 3,
        "deadline": 2,
        "destination": "Sector 14"
    },
    {
        "id": "P102",
        "weight": 4,
        "value": 80,
        "priority": 5,
        "deadline": 1,
        "destination": "Sector 17"
    },
    {
        "id": "P103",
        "weight": 7,
        "value": 150,
        "priority": 2,
        "deadline": 3,
        "destination": "Cyber Hub"
    },
    {
        "id": "P104",
        "weight": 3,
        "value": 60,
        "priority": 4,
        "deadline": 2,
        "destination": "MG Road"
    },
    {
        "id": "P105",
        "weight": 6,
        "value": 120,
        "priority": 5,
        "deadline": 1,
        "destination": "Sohna Road"
    },
    {
        "id": "P106",
        "weight": 2,
        "value": 50,
        "priority": 1,
        "deadline": 4,
        "destination": "Sector 14"
    }
]


# DELIVERY GRAPH
# Distance is measured in kilometres.

graph = {
    "Depot": {
        "Sector 14": 4,
        "Sector 17": 6,
        "MG Road": 8
    },

    "Sector 14": {
        "Depot": 4,
        "Sector 17": 3,
        "Cyber Hub": 7
    },

    "Sector 17": {
        "Depot": 6,
        "Sector 14": 3,
        "Cyber Hub": 4,
        "MG Road": 5
    },

    "Cyber Hub": {
        "Sector 14": 7,
        "Sector 17": 4,
        "MG Road": 3,
        "Sohna Road": 9
    },

    "MG Road": {
        "Depot": 8,
        "Sector 17": 5,
        "Cyber Hub": 3,
        "Sohna Road": 6
    },

    "Sohna Road": {
        "Cyber Hub": 9,
        "MG Road": 6
    }
}


# BOX CAPACITY
BOX_CAPACITY = 15

# STARTING LOCATION
START_LOCATION = "Depot"