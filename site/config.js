/* =========================================================================
   GYMBRO.TREN0 — SITE CONFIG
   Everything you're likely to want to change lives in this one file:
   brand name, socials, contact email, and every product's price / checkout
   link / preview link. Edit the values on the right of each colon only.
   ========================================================================= */

window.SITE_CONFIG = {

  brand: {
    name: "GYMBRO.TREN0",
    shortName: "GYMBRO",
    tagline: "Train with purpose.",
    tiktok: "https://www.tiktok.com/@gymbro.tren0",
    tiktokHandle: "@gymbro.tren0",
    instagram: "", // e.g. "https://instagram.com/yourhandle" — leave blank to hide
    email: "hello@gymbrotren0.com",
  },

  // Shown on the Contact section. Point this at a real inbox.
  contactEmail: "hello@gymbrotren0.com",

  // ---------------------------------------------------------------------
  // WORKOUT PROGRAMS
  // checkoutUrl: replace "#" with your real payment link (Stripe Payment
  // Link, Gumroad, Payhip, Lemon Squeezy, etc.) for each product.
  // previewFile: a free 2-page preview PDF already included in /previews.
  // ---------------------------------------------------------------------
  workoutPrograms: [
    {
      id: "beginner-3day",
      name: "Beginner 3-Day Foundations",
      tagline: "Your first program, done right.",
      level: "Beginner",
      length: "8 weeks",
      frequency: "3 days / week",
      price: 3,
      compareAtPrice: null,
      description:
        "A full-body strength program for your first year of training. Learn the big lifts, build a real base of strength, and turn up 3x a week without guesswork.",
      includes: [
        "3 full-body workouts (A / B / C)",
        "Sets, reps, rest & coaching cues for every exercise",
        "Warm-up routine",
        "Progression plan for 8 weeks",
        "Exercise substitutions for every lift",
        "Printable progress log",
      ],
      checkoutUrl: "https://shepshelovich.gumroad.com/l/fbsiks?wanted=true",
      previewFile: "previews/beginner-3day-foundations-preview.pdf",
      badge: "Best for beginners",
    },
    {
      id: "upper-lower-4day",
      name: "4-Day Upper / Lower",
      tagline: "Balanced strength & size, twice a week per muscle.",
      level: "Intermediate",
      length: "10 weeks",
      frequency: "4 days / week",
      price: 6,
      compareAtPrice: null,
      description:
        "Alternate upper and lower days to train every muscle group twice a week — one heavier day, one lighter, higher-rep day. Built for lifters with a few months of experience.",
      includes: [
        "4 structured workouts (Upper A/B, Lower A/B)",
        "Double-progression rep ranges",
        "Deload guidance every 4 weeks",
        "Exercise substitutions for every lift",
        "Printable progress log",
      ],
      checkoutUrl: "https://shepshelovich.gumroad.com/l/Gymbro?wanted=true",
      previewFile: "previews/upper-lower-4day-preview.pdf",
      badge: null,
    },
    {
      id: "hypertrophy-5day",
      name: "5-Day Hypertrophy Split",
      tagline: "One muscle group, fully focused, every day.",
      level: "Intermediate / Advanced",
      length: "10 weeks",
      frequency: "5 days / week",
      price: 9,
      compareAtPrice: null,
      description:
        "A classic body-part split — chest, back, legs, shoulders, arms — for lifters who want maximum exercise variety and volume on each muscle group once a week.",
      includes: [
        "5 body-part-focused workouts",
        "25+ exercises with coaching cues",
        "Volume-based progression tracking",
        "Exercise substitutions for every lift",
        "Printable progress log",
      ],
      checkoutUrl: "https://shepshelovich.gumroad.com/l/Gym?wanted=true",
      previewFile: "previews/hypertrophy-5day-preview.pdf",
      badge: "Most popular",
    },
    {
      id: "strength-focused",
      name: "Strength-Focused Program",
      tagline: "Squat. Bench. Deadlift. Press. Get stronger.",
      level: "Intermediate / Advanced",
      length: "12 weeks",
      frequency: "4 days / week",
      price: 9,
      compareAtPrice: null,
      description:
        "Built around the four foundational barbell lifts with lower reps and longer rest, for lifters chasing heavier numbers rather than a bigger pump.",
      includes: [
        "4 lift-focused sessions (Squat, Bench, Deadlift, Press)",
        "Linear progression scheme",
        "Deload guidance every 4-6 weeks",
        "Exercise substitutions for every lift",
        "Printable progress log",
      ],
      checkoutUrl: "https://shepshelovich.gumroad.com/l/Gymbrotren?wanted=true",
      previewFile: "previews/strength-focused-4day-preview.pdf",
      badge: null,
    },
  ],

  // ---------------------------------------------------------------------
  // MEAL PLANS / NUTRITION GUIDES
  // ---------------------------------------------------------------------
  mealPlans: [
    {
      id: "balanced-nutrition-guide",
      name: "Balanced Nutrition Guide",
      tagline: "Consistent, protein-forward eating — no crash diets.",
      length: "Use anytime, no time limit",
      price: 3,
      compareAtPrice: null,
      description:
        "A flexible menu of breakfast, lunch, dinner, and snack ideas built around protein, whole foods, and consistency — plus 5 simple recipes and a full grocery list.",
      includes: [
        "Breakfast, lunch, dinner & snack menus",
        "High-protein food list (animal & plant-based)",
        "5 simple recipes with ingredients & steps",
        "Full grocery list by category",
        "Meal-prep strategy",
        "Easy ingredient substitutions",
        "Blank weekly meal planner",
      ],
      checkoutUrl: "https://shepshelovich.gumroad.com/l/Gymbrotren0?wanted=true",
      previewFile: "previews/balanced-nutrition-guide-preview.pdf",
      badge: null,
    },
  ],

  // ---------------------------------------------------------------------
  // BUNDLES — combine products above at a discount.
  // Left empty for now (no bundles at launch). To add one later, push an
  // object here with: id, name, tagline, description, includes (array of
  // product ids from workoutPrograms/mealPlans), price, compareAtPrice,
  // checkoutUrl, badge.
  // ---------------------------------------------------------------------
  bundles: [],

  faq: [
    {
      q: "What do I get after I buy?",
      a: "Each purchase delivers a downloadable PDF guide — programs include weekly schedules, exercises, sets/reps/rest, and a progress tracker; the nutrition guide includes meal ideas, recipes, and a grocery list. You'll get a download link by email right after checkout.",
    },
    {
      q: "I'm brand new to the gym. Where should I start?",
      a: "Start with the Beginner 3-Day Foundations program, or the Starter Bundle if you also want the nutrition guide. It's built for your first months of consistent training.",
    },
    {
      q: "Do I need a gym membership?",
      a: "Yes — these programs are written for a standard commercial gym with access to barbells, dumbbells, cables, and machines. Most exercises list a substitution if a specific machine isn't available.",
    },
    {
      q: "Are these plans personalized to me?",
      a: "No. These are general fitness and nutrition guides for educational purposes, not individualized medical, dietary, or training advice. Please check with a doctor before starting a new program, especially if you're new to exercise, pregnant, or managing an injury or health condition.",
    },
    {
      q: "Can I get a refund?",
      a: "Reach out at the contact email below within 14 days of purchase and we'll sort it out — replace this with your real refund policy before launch.",
    },
    {
      q: "How long is each program?",
      a: "8 to 12 weeks depending on the program — full details are on each product page. All programs are designed to be repeated or followed by another program once complete.",
    },
  ],
};
