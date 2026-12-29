def create_student_profile():

    return {
        "past_tense": {
            "attempts": 0,
            "correct": 0,
            "hints_used": 0
        },

        "vocabulary": {
            "attempts": 0,
            "correct": 0,
            "hints_used": 0
        },

        "articles": {
            "attempts": 0,
            "correct": 0,
            "hints_used": 0
        },

        "prepositions": {
            "attempts": 0,
            "correct": 0,
            "hints_used": 0
        },

        "subject_verb_agreement": {
            "attempts": 0,
            "correct": 0,
            "hints_used": 0
        }
    }


if __name__ == "__main__":

    student = create_student_profile()

    for topic, performance in student.items():
        print(topic, performance)