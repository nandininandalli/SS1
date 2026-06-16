def group_users(users):
    teams = {}

    for user in users:
        # ONLY SINGLE INTEREST (no splitting)
        interest = user['interest'].strip().lower()

        team_name = f"Team {interest.capitalize()}"

        if team_name not in teams:
            teams[team_name] = []

        teams[team_name].append(user)

    return teams