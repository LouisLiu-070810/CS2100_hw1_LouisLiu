"""
HW 1: Housing Priority Calculator - Main Module

This is the main module that orchestrates the housing priority calculation
by using both the HousingQuestionAsker and HousingPriorityCalculator classes.
"""
from question_asker import HousingQuestionAsker
from priority_calculator import HousingPriorityCalculator

def calculate_score() -> int:
    """Orchestrate all steps using both classes:
      1) Create instances of HousingQuestionAsker and HousingPriorityCalculator
      2) Use HousingQuestionAsker to gather all information
      3) Use HousingPriorityCalculator to compute the final score
      4) Handle the logic for only asking graduation status if student is a senior
      Return total score.
      5) Implement the main calculation flow using both classes
    """
    asker = HousingQuestionAsker()
    calculator = HousingPriorityCalculator()
    total_points:int = 0
    class_year = asker.ask_class_year()
    total_points += calculator.points_for_class_year(class_year)

    if class_year == 4:
        grad_status = asker.ask_graduation_status()
        total_points += calculator.points_for_graduation(grad_status)

    credit_points = asker.ask_credits_earned()
    total_points += calculator.points_for_credits(credit_points)

    additional_responses = asker.ask_additional_questions()
    total_points += calculator.points_for_additional_questions(additional_responses)

    return total_points


def main() -> None:
    """Entry point: print header, compute score, print footer. (For easier readability)"""
    print("===== Housing Priority Calculator =====")
    total_score = calculate_score()
    print(f"Your total housing priority score is: {total_score}")
    print("===== Calculation Complete =====")



if __name__ == "__main__":
    main()
