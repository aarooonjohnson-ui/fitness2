def workout_plan(calories, goal="General Fitness"):
    goal_key = goal.strip().lower()

    if goal_key == "muscle gain":
        return [
            {
                "day": "Monday",
                "focus": "Chest",
                "exercises": [
                    "Barbell Bench Press - 5x6",
                    "Incline Dumbbell Press - 4x8",
                    "Cable Fly - 3x12"
                ]
            },
            {
                "day": "Tuesday",
                "focus": "Back",
                "exercises": [
                    "Deadlifts - 5x5",
                    "Seated Cable Row - 4x10",
                    "Lat Pulldown - 4x10"
                ]
            },
            {
                "day": "Wednesday",
                "focus": "Shoulders",
                "exercises": [
                    "Dumbbell Shoulder Press - 4x10",
                    "Lateral Raise - 4x12",
                    "Reverse Pec Deck - 3x15"
                ]
            },
            {
                "day": "Thursday",
                "focus": "Biceps",
                "exercises": [
                    "EZ-Bar Curls - 4x10",
                    "Incline Dumbbell Curls - 3x12",
                    "Cable Hammer Curls - 3x15"
                ]
            },
            {
                "day": "Friday",
                "focus": "Triceps",
                "exercises": [
                    "Skull Crushers - 4x10",
                    "Rope Pushdowns - 4x12",
                    "Weighted Dips - 3x8"
                ]
            },
            {
                "day": "Saturday",
                "focus": "Cardio/Yoga",
                "exercises": [
                    "Rowing Machine - 20 mins",
                    "Stretching + Foam Rolling",
                    "Light Mobility Flow"
                ]
            },
            {
                "day": "Sunday",
                "focus": "Rest",
                "exercises": [
                    "Rest and recovery",
                    "Hydration",
                    "Mobility stretching"
                ]
            }
        ]

    if goal_key == "strength":
        return [
            {
                "day": "Monday",
                "focus": "Chest",
                "exercises": [
                    "Flat Barbell Bench Press - 5x5",
                    "Close-Grip Bench Press - 4x6",
                    "Machine Chest Press - 3x8"
                ]
            },
            {
                "day": "Tuesday",
                "focus": "Back",
                "exercises": [
                    "Rack Pulls - 5x5",
                    "Weighted Pull-ups - 4x5",
                    "T-Bar Rows - 4x6"
                ]
            },
            {
                "day": "Wednesday",
                "focus": "Shoulders",
                "exercises": [
                    "Military Press - 5x5",
                    "Seated Dumbbell Press - 4x6",
                    "Face Pulls - 3x12"
                ]
            },
            {
                "day": "Thursday",
                "focus": "Biceps",
                "exercises": [
                    "Barbell Curls - 5x5",
                    "Chin-ups - 4x6",
                    "Preacher Curl Machine - 3x8"
                ]
            },
            {
                "day": "Friday",
                "focus": "Triceps",
                "exercises": [
                    "Close-Grip Bench Press - 5x5",
                    "Dips - 4x6",
                    "Cable Rope Pushdowns - 3x10"
                ]
            },
            {
                "day": "Saturday",
                "focus": "Cardio/Yoga",
                "exercises": [
                    "Assault Bike - 15 mins",
                    "Yoga Mobility Session",
                    "Light Rowing"
                ]
            },
            {
                "day": "Sunday",
                "focus": "Rest",
                "exercises": [
                    "Rest and recovery",
                    "Foam rolling",
                    "Active stretching"
                ]
            }
        ]

    if goal_key == "fat loss":
        return [
            {
                "day": "Monday",
                "focus": "Chest",
                "exercises": [
                    "Incline Dumbbell Press - 4x12",
                    "Cable Fly - 3x15",
                    "Push-ups - 3x15"
                ]
            },
            {
                "day": "Tuesday",
                "focus": "Back",
                "exercises": [
                    "Rowing Machine - 15 mins",
                    "Lat Pulldowns - 4x12",
                    "Single-Arm Cable Row - 3x15"
                ]
            },
            {
                "day": "Wednesday",
                "focus": "Shoulders",
                "exercises": [
                    "Arnold Press - 4x12",
                    "Cable Lateral Raise - 3x15",
                    "Battle Ropes - 3 x 30 sec"
                ]
            },
            {
                "day": "Thursday",
                "focus": "Biceps",
                "exercises": [
                    "Cable Curls - 4x15",
                    "Hammer Curls - 3x15",
                    "EZ-Bar Curls - 3x12"
                ]
            },
            {
                "day": "Friday",
                "focus": "Triceps",
                "exercises": [
                    "Rope Pushdowns - 4x15",
                    "Bench Dips - 3x15",
                    "Overhead Cable Extension - 3x12"
                ]
            },
            {
                "day": "Saturday",
                "focus": "Cardio/Yoga",
                "exercises": [
                    "Treadmill Intervals - 25 mins",
                    "Kettlebell Swings - 3x20",
                    "Yoga Stretch Flow"
                ]
            },
            {
                "day": "Sunday",
                "focus": "Rest",
                "exercises": [
                    "Rest and recovery",
                    "Hydration",
                    "Mobility stretching"
                ]
            }
        ]

    if goal_key == "endurance":
        return [
            {
                "day": "Monday",
                "focus": "Chest",
                "exercises": [
                    "Cable Chest Press - 3x15",
                    "Incline Dumbbell Fly - 3x15",
                    "Push-ups - 3x20"
                ]
            },
            {
                "day": "Tuesday",
                "focus": "Back",
                "exercises": [
                    "Rowing Machine - 20 mins",
                    "Straight-Arm Pulldowns - 3x15",
                    "Seated Cable Rows - 3x15"
                ]
            },
            {
                "day": "Wednesday",
                "focus": "Shoulders",
                "exercises": [
                    "Dumbbell Shoulder Press - 3x15",
                    "Cable Front Raises - 3x15",
                    "Band Pull-Aparts - 3 x 30 sec"
                ]
            },
            {
                "day": "Thursday",
                "focus": "Biceps",
                "exercises": [
                    "Cable Hammer Curls - 3x15",
                    "High-Rep Barbell Curls - 3x12",
                    "Incline Dumbbell Curls - 3x15"
                ]
            },
            {
                "day": "Friday",
                "focus": "Triceps",
                "exercises": [
                    "Cable Rope Pressdowns - 3x15",
                    "Dumbbell Overhead Extensions - 3x15",
                    "Bench Dips - 3x15"
                ]
            },
            {
                "day": "Saturday",
                "focus": "Cardio/Yoga",
                "exercises": [
                    "Treadmill - 30 mins",
                    "Cycling - 20 mins",
                    "Yoga Flow"
                ]
            },
            {
                "day": "Sunday",
                "focus": "Rest",
                "exercises": [
                    "Rest and recovery",
                    "Light walking",
                    "Mobility stretching"
                ]
            }
        ]

    # General fitness fallback
    if calories < 250:
        level = [
            {
                "day": "Monday",
                "focus": "Chest",
                "exercises": [
                    "Dumbbell Bench Press - 3x10",
                    "Cable Fly - 3x12",
                    "Push-ups - 3x12"
                ]
            },
            {
                "day": "Tuesday",
                "focus": "Back",
                "exercises": [
                    "Seated Row - 3x12",
                    "Lat Pulldown - 3x12",
                    "Back Extensions - 3x15"
                ]
            },
            {
                "day": "Wednesday",
                "focus": "Shoulders",
                "exercises": [
                    "Dumbbell Press - 3x10",
                    "Lateral Raises - 3x12",
                    "Face Pulls - 3x15"
                ]
            },
            {
                "day": "Thursday",
                "focus": "Biceps",
                "exercises": [
                    "Dumbbell Curls - 3x12",
                    "Cable Curls - 3x12",
                    "Hammer Curls - 3x15"
                ]
            },
            {
                "day": "Friday",
                "focus": "Triceps",
                "exercises": [
                    "Cable Pushdowns - 3x12",
                    "Bench Dips - 3x12",
                    "Overhead Cable Extension - 3x15"
                ]
            },
            {
                "day": "Saturday",
                "focus": "Cardio/Yoga",
                "exercises": [
                    "Elliptical - 20 mins",
                    "Yoga Flow - 20 mins",
                    "Stretching"
                ]
            },
            {
                "day": "Sunday",
                "focus": "Rest",
                "exercises": [
                    "Rest and recovery",
                    "Hydration",
                    "Mobility stretching"
                ]
            }
        ]
        return level

    elif calories < 500:
        return [
            {
                "day": "Monday",
                "focus": "Chest",
                "exercises": [
                    "Dumbbell Bench Press - 4x10",
                    "Cable Fly - 4x12",
                    "Incline Push-ups - 4x12"
                ]
            },
            {
                "day": "Tuesday",
                "focus": "Back",
                "exercises": [
                    "Lat Pulldown - 4x12",
                    "Seated Cable Row - 4x12",
                    "Single-Arm Dumbbell Row - 4x10"
                ]
            },
            {
                "day": "Wednesday",
                "focus": "Shoulders",
                "exercises": [
                    "Machine Shoulder Press - 4x10",
                    "Dumbbell Lateral Raises - 4x12",
                    "Face Pulls - 4x15"
                ]
            },
            {
                "day": "Thursday",
                "focus": "Biceps",
                "exercises": [
                    "Barbell Curls - 4x10",
                    "Preacher Curls - 4x12",
                    "Cable Hammer Curls - 4x12"
                ]
            },
            {
                "day": "Friday",
                "focus": "Triceps",
                "exercises": [
                    "Rope Pressdowns - 4x12",
                    "Skull Crushers - 4x10",
                    "Dips - 3x12"
                ]
            },
            {
                "day": "Saturday",
                "focus": "Cardio/Yoga",
                "exercises": [
                    "Treadmill - 25 mins",
                    "Vinyasa Yoga - 20 mins",
                    "Stretching"
                ]
            },
            {
                "day": "Sunday",
                "focus": "Rest",
                "exercises": [
                    "Rest and recovery",
                    "Foam rolling",
                    "Light walking"
                ]
            }
        ]

    else:
        return [
            {
                "day": "Monday",
                "focus": "Chest",
                "exercises": [
                    "Barbell Bench Press - 5x8",
                    "Cable Fly - 4x12",
                    "Dumbbell Press - 4x10"
                ]
            },
            {
                "day": "Tuesday",
                "focus": "Back",
                "exercises": [
                    "Deadlifts - 5x5",
                    "Pull-ups - 4x8",
                    "T-Bar Rows - 4x10"
                ]
            },
            {
                "day": "Wednesday",
                "focus": "Shoulders",
                "exercises": [
                    "Arnold Press - 4x10",
                    "Dumbbell Lateral Raises - 4x12",
                    "Face Pulls - 3x15"
                ]
            },
            {
                "day": "Thursday",
                "focus": "Biceps",
                "exercises": [
                    "EZ-Bar Curls - 4x10",
                    "Incline Dumbbell Curls - 3x12",
                    "Cable Curls - 3x15"
                ]
            },
            {
                "day": "Friday",
                "focus": "Triceps",
                "exercises": [
                    "Close-Grip Bench Press - 4x8",
                    "Skull Crushers - 4x10",
                    "Machine Dips - 3x12"
                ]
            },
            {
                "day": "Saturday",
                "focus": "Cardio/Yoga",
                "exercises": [
                    "HIIT - 20 mins",
                    "Power Yoga - 20 mins",
                    "Jump Rope - 15 mins"
                ]
            },
            {
                "day": "Sunday",
                "focus": "Rest",
                "exercises": [
                    "Rest and recovery",
                    "Mobility work",
                    "Active stretching"
                ]
            }
        ]


def diet_plan(calories):

    if calories < 250:
        return [
            "Oatmeal + fruits",
            "Grilled chicken",
            "Vegetables",
            "Drink 2L water"
        ]

    elif calories < 500:
        return [
            "Rice + Chicken",
            "Eggs",
            "Protein shake",
            "Mixed vegetables"
        ]

    else:
        return [
            "High protein meals",
            "Brown rice",
            "Fish/Chicken",
            "Protein shake",
            "Nuts"
        ]


def best_exercises(calories, bmi, goal="General Fitness"):
    goal_key = goal.strip().lower()

    if goal_key == "muscle gain":
        return {
            "Chest": ["Barbell Bench Press", "Cable Fly", "Incline Dumbbell Press"],
            "Back": ["Deadlifts", "Seated Cable Row", "Lat Pulldowns"],
            "Shoulders": ["Dumbbell Shoulder Press", "Lateral Raises", "Face Pulls"],
            "Biceps": ["EZ-Bar Curls", "Incline Dumbbell Curls", "Cable Hammer Curls"],
            "Triceps": ["Skull Crushers", "Rope Pushdowns", "Weighted Dips"],
            "Cardio/Yoga": ["Rowing Machine", "Stretching", "Mobility Work"]
        }

    if goal_key == "strength":
        return {
            "Chest": ["Flat Barbell Bench Press", "Close-Grip Bench Press", "Machine Chest Press"],
            "Back": ["Rack Pulls", "Weighted Pull-ups", "T-Bar Rows"],
            "Shoulders": ["Military Press", "Seated Dumbbell Press", "Cable Face Pulls"],
            "Biceps": ["Barbell Curls", "Chin-ups", "Preacher Curls"],
            "Triceps": ["Close-Grip Bench Press", "Cable Rope Pushdowns", "Skull Crushers"],
            "Cardio/Yoga": ["Assault Bike", "Yoga Mobility", "Light Rowing"]
        }

    if goal_key == "fat loss":
        return {
            "Chest": ["Incline Dumbbell Press", "Cable Fly", "Push-ups"],
            "Back": ["Rowing Machine", "Cable Row", "Lat Pulldowns"],
            "Shoulders": ["Arnold Press", "Cable Lateral Raises", "Battle Ropes"],
            "Biceps": ["Cable Curls", "Hammer Curls", "EZ-Bar Curls"],
            "Triceps": ["Rope Pushdowns", "Bench Dips", "Overhead Cable Extension"],
            "Cardio/Yoga": ["Treadmill Intervals", "Kettlebell Swings", "Yoga Flow"]
        }

    if goal_key == "endurance":
        return {
            "Chest": ["Cable Chest Press", "Incline Dumbbell Fly", "Push-ups"],
            "Back": ["Rowing Machine", "Straight-Arm Pulldowns", "Seated Cable Rows"],
            "Shoulders": ["Machine Shoulder Press", "Band Pull-Aparts", "Battle Ropes"],
            "Biceps": ["High-Rep Dumbbell Curls", "Cable Hammer Curls", "Incline Curls"],
            "Triceps": ["Rope Pressdowns", "Bench Dips", "Light Overhead Extensions"],
            "Cardio/Yoga": ["Treadmill", "Cycling", "Dynamic Stretching"]
        }

    if bmi < 18.5:
        return {
            "Chest": ["Dumbbell Press", "Cable Fly", "Incline Push-ups"],
            "Back": ["Seated Row", "Lat Pulldowns", "Supermans"],
            "Shoulders": ["Dumbbell Shoulder Press", "Front Raises", "Face Pulls"],
            "Biceps": ["Dumbbell Curls", "Hammer Curls", "Chin-ups (assisted)"],
            "Triceps": ["Cable Pushdowns", "Overhead Extensions", "Tricep Dips"],
            "Cardio/Yoga": ["Rowing Machine", "Stretching", "Light Yoga"]
        }

    if calories < 250:
        return {
            "Chest": ["Dumbbell Flyes", "Incline Push-ups", "Machine Chest Press"],
            "Back": ["Cable Row", "Straight-Arm Pulldowns", "Back Extensions"],
            "Shoulders": ["Dumbbell Shoulder Press", "Lateral Raises", "Face Pulls"],
            "Biceps": ["Cable Curls", "Dumbbell Curls", "Hammer Curls"],
            "Triceps": ["Cable Pushdowns", "Bench Dips", "Overhead Cable Extension"],
            "Cardio/Yoga": ["Walking", "Yoga Flow", "Light Cycling"]
        }

    if calories < 500:
        return {
            "Chest": ["Dumbbell Bench Press", "Cable Fly", "Incline Push-ups"],
            "Back": ["Bent-over Rows", "Lat Pulldowns", "Single-Arm Dumbbell Rows"],
            "Shoulders": ["Shoulder Press", "Arnold Press", "Rear Delt Flyes"],
            "Biceps": ["Barbell Curls", "Hammer Curls", "Preacher Curls"],
            "Triceps": ["Skull Crushers", "Dips", "Cable Pushdowns"],
            "Cardio/Yoga": ["Jogging", "Dynamic Yoga", "Cycling"]
        }

    return {
        "Chest": ["Barbell Bench Press", "Cable Fly", "Dumbbell Press"],
        "Back": ["Deadlifts", "Pull-ups", "T-Bar Rows"],
        "Shoulders": ["Arnold Press", "Lateral Raises", "Face Pulls"],
        "Biceps": ["EZ-Bar Curls", "Incline Dumbbell Curls", "Cable Curls"],
        "Triceps": ["Close-Grip Bench Press", "Skull Crushers", "Machine Dips"],
        "Cardio/Yoga": ["HIIT", "Power Yoga", "Jump Rope"]
    }
