// Landing page settings for the heated red-light knee massager.
// The page itself is tools/landing-template/index.html. Change text/prices here, then run:
//   tools/landing-deploy.sh heated-red-light-knee-massager
window.PAGE = {
  slug: "knee-massager",
  brand: "WarmKnee",                       // placeholder name, swap when the brand is picked
  shopDomain: "",                          // mother store, permanent xxxx.myshopify.com (empty = Buy button shows "not connected")
  currency: "$", currencyCode: "USD",
  discount: "",                            // auto-applied code at checkout, optional
  metaPixelId: "",                         // optional
  contactEmail: "",

  seoTitle: "WarmKnee | Heat, Red Light & Massage for Your Knees",
  seoDescription: "Cordless knee massager with soothing heat, red light and gentle vibration. 15 relaxing minutes after a long day.",
  announcementIcon: "gift",                // icon names: flame sun waves truck returns lock gift battery timer heart shield check
  announcement: "New Year offer: up to 50% off + free shipping",
  rating: "",                              // e.g. "4.8 · 1,200 reviews" once real reviews exist

  title: "Heat & Red Light Knee Massager",
  subtitle: "Soothing heat, red light and gentle massage in one cordless 15-minute session. Your new favourite way to unwind after a long day.",
  bullets: [
    "3 heat levels warm up in seconds",
    "Red light + gentle vibration massage",
    "Cordless, USB-C rechargeable, fits any knee",
    "Auto shut-off after 15 minutes"
  ],

  variantLabel: "Choose your version",
  variants: [
    { name: "Standard", note: "Heat + red light", price: 49.95, compareAt: 99.95, variantId: "" },
    { name: "Premium", note: "Heat + red light + vibration massage", price: 59.95, compareAt: 119.95, variantId: "", tag: "Most popular", default: true },
    { name: "His & Hers (2× Premium)", note: "One for each of you", price: 99.95, compareAt: 239.90, variantId: "", tag: "Best value" }
  ],
  buyText: "Buy now – free shipping",

  images: [
    "images/knee-hero.png",
    "images/knee-on-leg-couch.png",
    "images/knee-red-light-closeup.png",
    "images/knee-gift-unbox.png",
    "images/knee-golf-dad.png",
    "images/knee-in-box.png"
  ],

  trust: [
    { icon: "truck", text: "Free shipping" },
    { icon: "returns", text: "30-day returns" },
    { icon: "lock", text: "Secure checkout" }
  ],

  featuresTitle: "3 ways to relax, one device",
  features: [
    { icon: "flame", title: "Soothing heat", text: "Three warmth levels that wrap the whole knee in cosy heat." },
    { icon: "sun", title: "Red light", text: "A ring of red LEDs glows gently while you relax." },
    { icon: "waves", title: "Gentle massage", text: "Soft vibration in three modes, from calm to strong." }
  ],

  splits: [
    { image: "images/knee-on-leg-couch.png", title: "Your 15-minute evening ritual", text: "Strap it on, pick your heat, sit back with a tea. Cordless, so you can keep watching your show, reading or chatting while it does its thing." },
    { image: "images/knee-gift-unbox.png", title: "The gift for the parent who “never complains”", text: "Mum and Dad do everything for everyone else. Give them 15 warm, relaxing minutes for themselves every day." },
    { image: "images/knee-golf-dad.png", title: "Made for after the round, the walk, the long day", text: "Golf, gardening, a day on your feet: it's the warm wind-down your knees look forward to." }
  ],

  stepsTitle: "How it works",
  steps: [
    { title: "Strap it on", text: "The adjustable strap fits most knees, over clothes or on skin." },
    { title: "Pick your mode", text: "Choose heat, red light and vibration on the touch screen." },
    { title: "Relax for 15 min", text: "It switches off by itself. Recharge with USB-C." }
  ],

  inTheBox: {
    image: "images/knee-in-box.png",
    items: ["1× Knee massager", "1× Adjustable strap", "1× USB-C charging cable", "1× User manual"]
  },

  reviews: [],   // only real reviews here (from Shopify/Judge.me), leave empty until we have them

  faq: [
    { q: "Does it fit my knee?", a: "Yes, the strap adjusts to fit most knees. It can also be used on the elbow." },
    { q: "How long does the battery last?", a: "About 4–6 sessions per charge. It charges with any USB-C cable." },
    { q: "Can I use it every day?", a: "Yes, one or two 15-minute sessions a day. It turns off automatically." },
    { q: "Is it a medical device?", a: "No. It's a comfort and relaxation device that gives warmth and massage. If you have a medical condition, check with your doctor first." },
    { q: "How long does shipping take?", a: "Orders ship within 1–3 business days and usually arrive in 7–12 business days, with tracking." },
    { q: "What if I don't like it?", a: "You have 30 days to return it. Just contact us." }
  ],

  finalTitle: "Give your knees the warm-up they deserve",
  finalSub: "Free shipping · 30-day returns · Secure checkout"
};
