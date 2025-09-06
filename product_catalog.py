from product_data import products
# TODO: Step 1 - Print out the products to see the data that you are working with.

print(products[2])


# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.

customer_preferences = []

response = ""
while response != "N":
    print("Input a preference:")
    preference = input()
    # Add the customer preference to the list
    customer_preferences.append(preference)
    response = input("Do you want to add another preference? (Y/N): ").upper()
  

# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.

unique_preferences = set(customer_preferences)

# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []

for p in products:
    new_p = p.copy()
    new_p["tags"] = set(p["tags"]) 
    converted_products.append(new_p)



# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    '''
    Args:
        product_tags (set): A set of tags associated with a product.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        int: The number of matching tags between the product and customer.
    '''
    return len(product_tags & customer_tags)


# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    '''
    Args:
        products (list): A list of product dictionaries.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        list: A list of products containing product names and their match counts.
    '''
    recommendations = []

    for p in products:
        matches = count_matches(p["tags"], customer_tags)
        if matches > 0:
            recommendations.append({
                "name": p["name"],
                "matches": matches
            })
    
    recommendations.sort(key=lambda x: (-x["matches"], x["name"]))

    return recommendations




# TODO: Step 7 - Call your function and print the results
results = recommend_products(converted_products, unique_preferences)

print("\nRecommended Products:")
for r in results:
    print(f"- {r['name']} matches:({r['matches']})")


# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
#I used many loops, this helped me cycle through each record in my list
# 2. How might this code change if you had 1000+ products?
#If my dataset grew, I would probably use a databse and use indexing to filter through data more efficiently, but the logic would remian the same