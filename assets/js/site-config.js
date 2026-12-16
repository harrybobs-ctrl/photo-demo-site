/* =====================================================================
   CENTRAL CUSTOMER CONFIGURATION
   ---------------------------------------------------------------------
   Every customer (tenant) who should see a demo gets one entry in
   `tenants` below. The key is the customer's demo ID.

   Their unique demo link is:
     https://harrybobs-ctrl.github.io/photographydemo2/?c=<demo-id>
   e.g.
     https://harrybobs-ctrl.github.io/photographydemo2/?c=little-lotus-chennai

   The ID is remembered while the visitor browses, and every internal
   link keeps it, so all pages show that customer's details.

   To add a customer: copy one block, change the key and the values.
   Leave a social URL as "" to hide that icon.
   ===================================================================== */
window.SITE_CONFIG = {
  /* Public base URL of the site, used for canonical/OG tags and sitemap.
     Replace with your GitHub Pages URL (keep the trailing slash). */
  siteUrl: "https://harrybobs-ctrl.github.io/photographydemo2/",

  /* Tenant shown when no ?c= is given or the ID is unknown. */
  defaultTenant: "little-lotus-chennai",

  tenants: {
    "little-lotus-chennai": {
      businessName: "Little Lotus Studios",
      tagline: "Where little moments become lifelong memories.",
      photographerName: "Karthik Raman",
      phone: "+91 98765 43210",
      whatsapp: "919876543210",            // digits only, with country code
      email: "hello@littlelotusstudios.in",
      address: "2nd Floor, Lotus Arcade, 14 Usman Road, T. Nagar, Chennai, Tamil Nadu 600017",
      city: "Chennai",
      state: "Tamil Nadu",
      areasServed: ["T. Nagar", "Adyar", "Anna Nagar", "Velachery", "OMR", "ECR", "Mylapore", "Nungambakkam", "Porur", "Tambaram", "Guindy", "Sholinganallur"],
      googleMapsUrl: "https://maps.google.com/?q=T.+Nagar+Chennai",
      facebook: "https://www.facebook.com/",
      instagram: "https://www.instagram.com/",
      youtube: "https://www.youtube.com/",
      pinterest: "https://www.pinterest.com/",
      foundedYear: 2018,
      stats: { shoots: "2000+", families: "1800+", rating: "4.9", years: "8" },
      reviews: "1,200+",
      hours: [
        ["Mon – Thu", "6:30 AM – 9:30 PM"],
        ["Friday", "6:30 AM – 9:00 PM"],
        ["Saturday", "6:00 AM – 11:00 PM"],
        ["Sunday", "6:00 AM – 9:30 PM"],
        ["Lunch break", "1:30 PM – 2:00 PM"]
      ]
    },

    "rangoli-frames-hyderabad": {
      businessName: "Rangoli Frames",
      tagline: "Your family's story, framed with love.",
      photographerName: "Sneha Reddy",
      phone: "+91 90000 12345",
      whatsapp: "919000012345",
      email: "studio@rangoliframes.in",
      address: "Plot 22, Road No. 10, Jubilee Hills, Hyderabad, Telangana 500033",
      city: "Hyderabad",
      state: "Telangana",
      areasServed: ["Gachibowli", "Kondapur", "Madhapur", "Hitech City", "Jubilee Hills", "Banjara Hills", "Kukatpally", "Miyapur", "Manikonda", "Secunderabad", "Begumpet", "Ameerpet"],
      googleMapsUrl: "https://maps.google.com/?q=Jubilee+Hills+Hyderabad",
      facebook: "https://www.facebook.com/",
      instagram: "https://www.instagram.com/",
      youtube: "",
      pinterest: "",
      foundedYear: 2016,
      stats: { shoots: "3500+", families: "2500+", rating: "4.8", years: "10" },
      reviews: "900+",
      hours: [
        ["Mon – Sat", "9:00 AM – 8:00 PM"],
        ["Sunday", "10:00 AM – 6:00 PM"]
      ]
    },

    "kovai-clicks-coimbatore": {
      businessName: "Kovai Clicks Photography",
      tagline: "Candid stories from the heart of Kongu Nadu.",
      photographerName: "Arun Prakash",
      phone: "+91 94430 55555",
      whatsapp: "919443055555",
      email: "book@kovaiclicks.in",
      address: "45 DB Road, R.S. Puram, Coimbatore, Tamil Nadu 641002",
      city: "Coimbatore",
      state: "Tamil Nadu",
      areasServed: ["R.S. Puram", "Gandhipuram", "Peelamedu", "Saibaba Colony", "Race Course", "Saravanampatti", "Singanallur", "Vadavalli", "Thudiyalur", "Ganapathy", "Pollachi", "Tiruppur"],
      googleMapsUrl: "https://maps.google.com/?q=RS+Puram+Coimbatore",
      facebook: "https://www.facebook.com/",
      instagram: "https://www.instagram.com/",
      youtube: "https://www.youtube.com/",
      pinterest: "",
      foundedYear: 2019,
      stats: { shoots: "1500+", families: "1200+", rating: "4.9", years: "7" },
      reviews: "650+",
      hours: [
        ["Mon – Sun", "7:00 AM – 9:00 PM"]
      ]
    }
  }
};
