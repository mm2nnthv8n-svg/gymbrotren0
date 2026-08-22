# -*- coding: utf-8 -*-
from reportlab.lib.units import inch
from reportlab.platypus import Spacer, PageBreak, NextPageTemplate, ListFlowable, ListItem
from brand import (BrandDoc, cover_flowables, toc_flowables, disclaimer_block,
                    std_table, P, section_rule, styles)

OUT = "/home/claude/gymbro/pdfs"


def bullets(items, style="Body"):
    return ListFlowable([ListItem(P(i, style), leftIndent=4) for i in items],
                         bulletType="bullet", leftIndent=14, bulletFontName="Helvetica",
                         start=None)


def meal_table(rows, col_widths=(2.3 * inch, 3.55 * inch)):
    header = [P("Idea", "CellHead"), P("What's in it", "CellHead")]
    data = [header] + [[P(a, "CellBold"), P(b, "Cell")] for a, b in rows]
    return std_table(data, list(col_widths))


def recipe_block(title, servings, time, ingredients, steps):
    flows = [P(title, "H3")]
    flows.append(P(f"<i>Serves {servings} · {time}</i>", "BodySmall"))
    flows.append(P("<b>Ingredients:</b> " + "; ".join(ingredients), "Body"))
    step_text = "<br/>".join([f"{i+1}. {s}" for i, s in enumerate(steps)])
    flows.append(P(step_text, "Body"))
    flows.append(Spacer(1, 8))
    return flows


def build():
    doc = BrandDoc(f"{OUT}/balanced-nutrition-guide.pdf", doc_title="Balanced Nutrition Guide")
    story = []

    story += cover_flowables(
        kicker="Nutrition Guide",
        title="Balanced Eating\nGuide",
        subtitle="Practical meal ideas, simple recipes, and grocery lists to build consistent, protein-forward eating habits — no crash diets, no gimmicks.",
        meta_lines=["General nutrition education", "Not individualized medical advice"],
    )
    story.append(NextPageTemplate("Body"))
    story.append(PageBreak())

    story += disclaimer_block(
        extra=("This guide does not prescribe calorie targets, restrictive diets, or weight-loss "
               "promises. It is meant to help you eat balanced, adequate meals consistently. If you "
               "have a medical condition, a history of disordered eating, or specific nutrition needs, "
               "please work with a registered dietitian or physician.")
    )

    toc_entries = [
        "How to Use This Guide", "Breakfast Options", "Lunch Options", "Dinner Options",
        "Snack Options", "High-Protein Food Ideas", "Simple Recipes", "Grocery List",
        "Meal-Prep Ideas", "Easy Substitutions", "Blank Weekly Meal Planner",
    ]
    story += toc_flowables(toc_entries)
    story.append(PageBreak())

    # How to use
    story.append(P("How to Use This Guide", "H1"))
    story.append(P(
        "This guide is built around one idea: consistency beats perfection. Rather than handing you a "
        "rigid meal plan, it gives you a rotating menu of balanced options for each meal of the day, so "
        "you can mix and match based on what you have, what you're craving, and your schedule. Aim to "
        "build most meals around a protein source, a carbohydrate source, some vegetables or fruit, and "
        "a source of healthy fat. Eat until you're comfortably satisfied, prioritize whole and minimally "
        "processed foods most of the time, and stay hydrated throughout the day.", "Body"))
    story.append(P(
        "This is general education, not a prescription — everyone's needs differ based on body size, "
        "activity level, goals, and health history. Use this as a flexible framework, not a strict rulebook.",
        "Body"))
    story.append(PageBreak())

    # Breakfast
    story.append(P("Breakfast Options", "H1"))
    story.append(meal_table([
        ("Greek yogurt bowl", "Greek yogurt, berries, granola, drizzle of honey"),
        ("Veggie egg scramble", "3 eggs, spinach, peppers, onion, side of whole-grain toast"),
        ("Overnight oats", "Rolled oats, milk of choice, chia seeds, banana, peanut butter"),
        ("Protein smoothie", "Protein powder, frozen fruit, spinach, milk, oats"),
        ("Cottage cheese & fruit", "Cottage cheese, pineapple or peaches, cinnamon"),
        ("Breakfast burrito", "Scrambled eggs, black beans, cheese, salsa, whole-wheat tortilla"),
        ("Avocado toast + egg", "Whole-grain toast, mashed avocado, fried or poached egg, chili flakes"),
    ]))
    story.append(PageBreak())

    # Lunch
    story.append(P("Lunch Options", "H1"))
    story.append(meal_table([
        ("Chicken & rice bowl", "Grilled chicken, rice, roasted vegetables, sauce of choice"),
        ("Turkey & hummus wrap", "Whole-wheat wrap, turkey, hummus, spinach, tomato, cucumber"),
        ("Big protein salad", "Mixed greens, grilled protein, chickpeas, veggies, olive oil dressing"),
        ("Tuna or chicken salad pita", "Tuna/chicken, greek yogurt or light mayo, celery, whole-wheat pita"),
        ("Grain bowl", "Quinoa or farro, black beans, corn, avocado, salsa, lime"),
        ("Leftover-night stir-fry", "Lean protein, mixed veggies, rice, soy-based sauce"),
        ("Soup & sandwich", "Bean or lentil soup, whole-grain sandwich with lean protein"),
    ]))
    story.append(PageBreak())

    # Dinner
    story.append(P("Dinner Options", "H1"))
    story.append(meal_table([
        ("Sheet-pan chicken & veggies", "Chicken thighs/breast, potatoes, broccoli, olive oil, seasoning"),
        ("Salmon & sweet potato", "Baked salmon, roasted sweet potato, green beans"),
        ("Lean beef or turkey chili", "Ground beef/turkey, beans, tomatoes, peppers, spices"),
        ("Shrimp or tofu stir-fry", "Shrimp or tofu, mixed vegetables, rice or noodles, stir-fry sauce"),
        ("Turkey taco bowl", "Ground turkey, rice, beans, lettuce, salsa, cheese"),
        ("Baked cod with quinoa", "Baked cod, quinoa, roasted asparagus, lemon"),
        ("Pasta with lean protein", "Whole-wheat pasta, marinara, ground turkey or chicken, side salad"),
    ]))
    story.append(PageBreak())

    # Snacks
    story.append(P("Snack Options", "H1"))
    story.append(meal_table([
        ("Greek yogurt & berries", "High protein, fits in a small container"),
        ("Apple & peanut butter", "Fiber + protein + healthy fat"),
        ("Protein shake", "Protein powder + water or milk"),
        ("Trail mix (measured portion)", "Nuts, seeds, dried fruit"),
        ("Hard-boiled eggs", "Simple, portable protein"),
        ("Cottage cheese & pineapple", "High protein, sweet and savory"),
        ("Hummus & veggie sticks", "Carrots, cucumber, bell pepper + hummus"),
        ("Rice cakes & almond butter", "Light carb + healthy fat"),
    ]))
    story.append(PageBreak())

    # High protein
    story.append(P("High-Protein Food Ideas", "H1"))
    story.append(P("Keep a mix of these on hand so a protein source is always within reach.", "Body"))
    cols = [
        ["Animal-based", "Plant-based"],
        ["Chicken breast & thighs", "Tofu & tempeh"],
        ["Lean ground beef or turkey", "Lentils"],
        ["Eggs & egg whites", "Black beans, chickpeas, kidney beans"],
        ["Greek yogurt & cottage cheese", "Edamame"],
        ["Salmon, cod, tuna, shrimp", "Quinoa"],
        ["Whey or casein protein powder", "Plant-based protein powder"],
        ["Turkey or chicken sausage", "Seitan"],
        ["Low-fat milk or cheese", "Nuts, seeds, nut butters (moderate — also high fat)"],
    ]
    story.append(std_table(cols, [2.9 * inch, 2.95 * inch]))
    story.append(PageBreak())

    # Recipes
    story.append(P("Simple Recipes", "H1"))
    story.append(section_rule())
    for block in [
        recipe_block("High-Protein Overnight Oats", 1, "5 min prep + overnight",
                     ["1/2 cup rolled oats", "1 scoop protein powder", "3/4 cup milk of choice",
                      "1 tbsp chia seeds", "1/2 banana, sliced", "1 tsp honey"],
                     ["Stir oats, protein powder, chia seeds, and milk together in a jar.",
                      "Cover and refrigerate overnight (at least 4 hours).",
                      "Top with banana and honey before eating."]),
        recipe_block("Sheet-Pan Chicken & Vegetables", 4, "15 min prep, 30 min cook",
                     ["1.5 lb chicken breast or thighs", "2 cups broccoli florets",
                      "2 cups baby potatoes, halved", "2 tbsp olive oil",
                      "1 tsp garlic powder, salt, pepper, paprika"],
                     ["Preheat oven to 425°F (220°C).",
                      "Toss chicken, broccoli, and potatoes with oil and seasoning on a sheet pan.",
                      "Spread into a single layer and roast 25-30 minutes until chicken reaches 165°F internally.",
                      "Divide into containers for meal prep or serve immediately."]),
        recipe_block("One-Pan Turkey & Bean Chili", 6, "10 min prep, 35 min cook",
                     ["1 lb ground turkey", "1 can black beans, drained", "1 can kidney beans, drained",
                      "1 can diced tomatoes", "1 diced onion", "1 diced bell pepper",
                      "2 tbsp chili powder, 1 tsp cumin, salt to taste"],
                     ["Brown turkey with onion and pepper in a large pot over medium heat.",
                      "Add beans, tomatoes, and spices; stir to combine.",
                      "Simmer uncovered 25-30 minutes, stirring occasionally.",
                      "Portion into containers — freezes well for up to 3 months."]),
        recipe_block("Greek Yogurt Protein Bowl", 1, "5 min",
                     ["1 cup plain Greek yogurt", "1/2 cup mixed berries", "2 tbsp granola",
                      "1 tsp honey or maple syrup", "1 tsp chia seeds"],
                     ["Spoon yogurt into a bowl.",
                      "Top with berries, granola, chia seeds, and a drizzle of honey."]),
        recipe_block("Shrimp & Vegetable Stir-Fry", 3, "10 min prep, 15 min cook",
                     ["1 lb shrimp, peeled", "3 cups mixed stir-fry vegetables", "2 cups cooked rice",
                      "3 tbsp low-sodium soy sauce", "1 tbsp sesame oil", "1 clove garlic, minced",
                      "1 tsp fresh ginger, minced"],
                     ["Heat sesame oil in a large pan or wok over medium-high heat.",
                      "Add garlic and ginger, cook 30 seconds until fragrant.",
                      "Add shrimp, cook 2-3 minutes per side until pink, then remove.",
                      "Add vegetables to the pan, stir-fry 4-5 minutes until crisp-tender.",
                      "Return shrimp to the pan, add soy sauce, toss to combine, and serve over rice."]),
    ]:
        story += block
    story.append(PageBreak())

    # Grocery list
    story.append(P("Grocery List", "H1"))
    story.append(P("A general-purpose shopping list covering the ingredients used throughout this "
                    "guide — check off what you need for the week.", "Body"))
    grocery = {
        "Protein": ["Chicken breast/thighs", "Ground turkey or beef (lean)", "Eggs", "Greek yogurt",
                    "Cottage cheese", "Salmon or white fish", "Shrimp", "Tofu or tempeh",
                    "Protein powder", "Canned beans (black, kidney, chickpea)"],
        "Carbohydrates": ["Rolled oats", "Rice (white or brown)", "Quinoa", "Whole-wheat bread",
                           "Whole-wheat tortillas", "Potatoes / sweet potatoes", "Whole-wheat pasta"],
        "Produce": ["Spinach", "Broccoli", "Bell peppers", "Onions", "Garlic", "Berries", "Bananas",
                    "Apples", "Avocado", "Tomatoes", "Cucumber", "Mixed greens"],
        "Pantry / Fats": ["Olive oil", "Peanut or almond butter", "Nuts & seeds", "Chia seeds",
                           "Honey or maple syrup", "Low-sodium soy sauce", "Spices (garlic powder, "
                           "cumin, chili powder, paprika)", "Salsa", "Hummus"],
        "Dairy / Alternatives": ["Milk (dairy or plant-based)", "Shredded cheese", "Plain yogurt"],
    }
    for cat, items in grocery.items():
        story.append(P(cat, "H3"))
        story.append(bullets(items, "Body"))
    story.append(PageBreak())

    # Meal prep
    story.append(P("Meal-Prep Ideas", "H1"))
    story.append(bullets([
        "Pick one protein, one carb, and two vegetables to batch-cook each week, then mix and match "
        "them into different meals so it doesn't feel repetitive.",
        "Cook grains (rice, quinoa) and proteins in bulk on a day off, then portion into containers for "
        "the next 3-4 days — most cooked proteins and grains keep well in the fridge for about 4 days.",
        "Wash and chop vegetables right after grocery shopping so they're ready to cook or snack on all week.",
        "Keep a few 'emergency' options on hand — frozen vegetables, canned beans, pre-cooked grain "
        "pouches — for busy days when a full cook session isn't realistic.",
        "Use freezer-friendly recipes (like chili or soup) to build a backlog of ready-to-heat meals.",
        "Portion snacks into small containers or bags right after shopping so grabbing a balanced snack "
        "is as easy as grabbing a bag of chips.",
    ], "Body"))
    story.append(PageBreak())

    # Substitutions
    story.append(P("Easy Substitutions", "H1"))
    sub_rows = [
        ("White rice", "Brown rice, quinoa, or cauliflower rice"),
        ("Ground beef", "Ground turkey, chicken, or lentils"),
        ("Regular pasta", "Whole-wheat or legume-based pasta"),
        ("Mayo", "Plain Greek yogurt or mashed avocado"),
        ("Sour cream", "Plain Greek yogurt"),
        ("Cow's milk", "Soy, oat, or almond milk"),
        ("Regular soy sauce", "Low-sodium soy sauce or coconut aminos"),
        ("Sugary granola", "Plain oats toasted with a little cinnamon"),
        ("Fried foods", "Air-fried or oven-baked versions"),
        ("Soda", "Sparkling water with a splash of juice"),
    ]
    story.append(std_table([[P("Instead of", "CellHead"), P("Try", "CellHead")]] +
                            [[P(a, "CellBold"), P(b, "Cell")] for a, b in sub_rows],
                            [2.6 * inch, 3.25 * inch]))
    story.append(PageBreak())

    # Blank planner
    story.append(P("Blank Weekly Meal Planner", "H1"))
    story.append(P("Fill this in at the start of each week to plan your meals around your schedule.", "Body"))
    story.append(Spacer(1, 8))
    header = [P("Day", "CellHead"), P("Breakfast", "CellHead"), P("Lunch", "CellHead"),
              P("Dinner", "CellHead"), P("Snacks", "CellHead")]
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    rows = [header] + [[P(d, "CellBold"), "", "", "", ""] for d in days]
    story.append(std_table(rows, [0.65 * inch, 1.35 * inch, 1.35 * inch, 1.35 * inch, 1.2 * inch]))

    doc.build(story)
    print("built nutrition guide")


if __name__ == "__main__":
    build()
