# JJSpectre
# ITSC 1212 – Project 2, UNC Charlotte (Fall 2026)
#
# Customer Rating Collector
# Collects five customer ratings (1 to 5 stars) for a NinerTech product,
# draws a diagram of how the ratings are spread out, and uses a set of rules
# to categorize the product and recommend what the team should do next.

# Decision Rules
# Inputs: product name (str), five ratings (int, each from 1 to 5)
#
# Valid Input:
#   every rating is between 1 and 5   -> continue
#   any rating is outside 1 to 5      -> show an error and stop
#
# Overall Category (based on the average rating):
#   average >= 4.5          -> "Outstanding"
#   3.5 <= average < 4.5    -> "Positive"
#   2.5 <= average < 3.5    -> "Mixed"
#   average < 2.5           -> "Negative"
#
# Recommendation (an "unhappy" rating is a 1 or a 2):
#   average >= 4.0 and no unhappy ratings     -> Feature the product in marketing
#   3 or more unhappy ratings or average < 2.5 -> Pause sales and investigate
#   at least 1 unhappy rating                 -> Follow up with unhappy customers
#   anything else                             -> Keep collecting feedback

# Check whether one rating is within the allowed range of 1 to 5.
def is_valid_rating(rating):
    if rating >= 1 and rating <= 5:
        return True
    else:
        return False


# Count every rating that matches the requested star value.
def count_rating(target, r1, r2, r3, r4, r5):
    count = 0

    # Check each rating separately so that all matching ratings are counted.
    if r1 == target:
        count = count + 1
    if r2 == target:
        count = count + 1
    if r3 == target:
        count = count + 1
    if r4 == target:
        count = count + 1
    if r5 == target:
        count = count + 1

    return count


# Collect the product name and convert the five ratings to integers.
product_name = input("What product are these ratings for? ")

print("Enter each customer's rating from 1 to 5.")
r1 = int(input("Customer 1 rating: "))
r2 = int(input("Customer 2 rating: "))
r3 = int(input("Customer 3 rating: "))
r4 = int(input("Customer 4 rating: "))
r5 = int(input("Customer 5 rating: "))

# Create a report only when all five ratings are valid.
if (is_valid_rating(r1) and is_valid_rating(r2)
        and is_valid_rating(r3) and is_valid_rating(r4)
        and is_valid_rating(r5)):

    # Count how many customers selected each star value.
    s1 = count_rating(1, r1, r2, r3, r4, r5)
    s2 = count_rating(2, r1, r2, r3, r4, r5)
    s3 = count_rating(3, r1, r2, r3, r4, r5)
    s4 = count_rating(4, r1, r2, r3, r4, r5)
    s5 = count_rating(5, r1, r2, r3, r4, r5)

    # Calculate the average and count customers who gave 1 or 2 stars.
    average_rating = (r1 + r2 + r3 + r4 + r5) / 5
    unhappy_customers = s1 + s2

    # Check category thresholds from highest to lowest.
    if average_rating >= 4.5:
        category = "Outstanding"
    elif average_rating >= 3.5:
        category = "Positive"
    elif average_rating >= 2.5:
        category = "Mixed"
    else:
        category = "Negative"

    # Apply the recommendation rules in order, using the first match.
    if average_rating >= 4.0 and unhappy_customers == 0:
        recommendation = "Feature the product in the next marketing campaign."
    elif unhappy_customers >= 3 or average_rating < 2.5:
        recommendation = "Pause sales and investigate."
    elif unhappy_customers >= 1:
        recommendation = "Follow up with unhappy customers."
    else:
        recommendation = "Make no changes and keep collecting feedback."

    # Display the product name and rating distribution; each # is one rating.
    print()
    print("========== Customer Rating Report ==========")
    print("Product:", product_name)
    print()
    print("Rating Breakdown:")
    print("5 stars |", "#" * s5, "(" + str(s5) + ")")
    print("4 stars |", "#" * s4, "(" + str(s4) + ")")
    print("3 stars |", "#" * s3, "(" + str(s3) + ")")
    print("2 stars |", "#" * s2, "(" + str(s2) + ")")
    print("1 star  |", "#" * s1, "(" + str(s1) + ")")

    # Display the calculated results, category, and recommended action.
    print()
    print("Average rating:", average_rating, "out of 5")
    print("Unhappy customers (1 or 2 stars):", unhappy_customers)
    print("--------------------------------------------")
    print("Overall category:", category)
    print("Recommendation:", recommendation)
    print("============================================")

else:
    # Show an error instead of a report if any rating is outside 1 to 5.
    print("Error: All ratings must be between 1 and 5.")

