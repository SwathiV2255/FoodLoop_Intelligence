
from ortools.sat.python import cp_model

from modules.eligibility import check_eligibility
from modules.distance_calculation import calculate_distance


def optimize_allocation(food_records, recipients):

    eligible_pairs = []

    # Step 1: Find eligible food-recipient combinations
    for food in food_records:
        for recipient in recipients:

            result = check_eligibility(food, recipient)

            if not result["eligible"]:
                continue

            if (
                food.get("donor_latitude") is None
                or food.get("donor_longitude") is None
                or recipient.get("latitude") is None
                or recipient.get("longitude") is None
            ):
                continue

            distance = calculate_distance(
                float(food["donor_latitude"]),
                float(food["donor_longitude"]),
                float(recipient["latitude"]),
                float(recipient["longitude"])
            )

            eligible_pairs.append({
                "food": food,
                "recipient": recipient,
                "distance": distance
            })

    if not eligible_pairs:
        return {
            "allocations": [],
            "unallocated_food": food_records,
            "total_allocated_kg": 0,
            "total_distance_km": 0
        }

    # Convert kilograms into integer grams
    def kg_to_grams(value):
        return int(round(float(value) * 1000))

    # Step 2: Build optimization model
    def build_model(target_quantity=None):

        model = cp_model.CpModel()
        variables = {}

        for i in range(len(eligible_pairs)):
            variables[i] = model.NewBoolVar(f"allocation_{i}")

        # Constraint 1: Each food item can be allocated only once
        for food in food_records:

            food_variables = [
                variables[i]
                for i, pair in enumerate(eligible_pairs)
                if pair["food"]["food_id"] == food["food_id"]
            ]

            if food_variables:
                model.Add(sum(food_variables) <= 1)

        # Constraint 2: Recipient capacity cannot be exceeded
        for recipient in recipients:

            recipient_variables = []

            for i, pair in enumerate(eligible_pairs):

                if pair["recipient"]["recipient_id"] == recipient["recipient_id"]:

                    quantity = kg_to_grams(
                        pair["food"]["quantity_kg"]
                    )

                    recipient_variables.append(
                        quantity * variables[i]
                    )

            if recipient_variables:

                capacity = kg_to_grams(
                    recipient["capacity_kg"]
                )

                model.Add(sum(recipient_variables) <= capacity)

        # Total allocated quantity in grams
        total_quantity = sum(
            kg_to_grams(pair["food"]["quantity_kg"]) * variables[i]
            for i, pair in enumerate(eligible_pairs)
        )

        if target_quantity is None:
            model.Maximize(total_quantity)

        else:
            model.Add(total_quantity == target_quantity)

            total_distance = sum(
                int(round(pair["distance"] * 1000)) * variables[i]
                for i, pair in enumerate(eligible_pairs)
            )

            model.Minimize(total_distance)

        return model, variables

    # Step 3: Maximize allocated food quantity
    model, variables = build_model()

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        raise RuntimeError("Food allocation optimization failed.")

    maximum_quantity = sum(
        kg_to_grams(pair["food"]["quantity_kg"])
        * solver.Value(variables[i])
        for i, pair in enumerate(eligible_pairs)
    )

    # Step 4: Minimize distance while maintaining maximum quantity
    model, variables = build_model(maximum_quantity)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        raise RuntimeError("Distance optimization failed.")

    # Step 5: Collect allocation results
    allocations = []
    allocated_food_ids = set()
    total_distance = 0

    for i, pair in enumerate(eligible_pairs):

        if solver.Value(variables[i]) == 1:

            food = pair["food"]
            recipient = pair["recipient"]
            distance = pair["distance"]

            allocations.append({
                "food_name": food["food_name"],
                "quantity_kg": float(food["quantity_kg"]),
                "recipient_name": recipient["recipient_name"],
                "distance_km": distance
            })

            allocated_food_ids.add(food["food_id"])
            total_distance += distance

    # Step 6: Identify unallocated food
    unallocated_food = [
        food for food in food_records
        if food["food_id"] not in allocated_food_ids
    ]

    return {
        "allocations": allocations,
        "unallocated_food": unallocated_food,
        "total_allocated_kg": maximum_quantity / 1000,
        "total_distance_km": round(total_distance, 2)
    }
