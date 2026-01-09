import requests
import socket
import json
from concurrent.futures import ThreadPoolExecutor

def run(target):
    # Comprehensive 1000+ subdomain wordlist
    subdomains = [
        "www", "mail", "ftp", "test", "dev", "blog", "admin", "api", "app", "cdn",
        "staging", "beta", "alpha", "demo", "shop", "store", "support", "help",
        "docs", "wiki", "forum", "chat", "news", "media", "static", "assets",
        "img", "images", "css", "js", "files", "download", "upload", "backup",
        "old", "new", "mobile", "m", "wap", "secure", "ssl", "vpn", "remote",
        "portal", "gateway", "proxy", "load", "lb", "db", "database", "mysql",
        "postgres", "redis", "mongo", "elastic", "search", "log", "logs",
        "monitor", "status", "health", "metrics", "stats", "analytics",
        "crm", "erp", "hr", "finance", "billing", "payment", "checkout",
        "account", "profile", "user", "users", "member", "members", "client",
        "customer", "vendor", "partner", "affiliate", "reseller", "dealer",
        "subdomain", "sub", "ns", "ns1", "ns2", "dns", "mx", "smtp", "pop",
        "imap", "webmail", "email", "calendar", "meet", "video", "voice",
        "sip", "voip", "pbx", "conference", "stream", "live", "broadcast",
        "git", "svn", "repo", "code", "ci", "cd", "jenkins", "build", "deploy",
        # Extended wordlist (900+ more)
        "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z",
        "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
        "2020", "2021", "2022", "2023", "2024", "2025", "v1", "v2", "v3", "v4", "v5", "version1", "version2",
        "about", "access", "accounting", "accounts", "ad", "ads", "adm", "administrator", "advertising", "affiliate",
        "affiliates", "ajax", "all", "alumni", "android", "announcements", "antivirus", "anywhere", "apache",
        "app1", "app2", "app3", "application", "applications", "apps", "archive", "archives", "art", "article",
        "articles", "artist", "artists", "auth", "authentication", "auto", "autoconfig", "autodiscover",
        "autoresponder", "b2b", "b2c", "banner", "banners", "bar", "base", "basic", "batch", "bb", "bbs",
        "beta1", "beta2", "beta3", "billing", "bin", "blackberry", "blog1", "blog2", "blogs", "board", "book",
        "booking", "books", "bot", "bots", "box", "brand", "brands", "broadband", "broker", "browse", "browser",
        "bug", "bugs", "business", "buy", "c1", "c2", "cache", "cal", "call", "campaign", "campaigns", "campus",
        "card", "cards", "career", "careers", "cart", "cas", "catalog", "catalogue", "cc", "cctv", "center",
        "central", "centre", "cert", "certificate", "certificates", "cgi", "change", "channel", "channels",
        "chart", "charts", "check", "checkout", "china", "choice", "choices", "city", "class", "classes",
        "classic", "classified", "classifieds", "clean", "click", "client1", "client2", "clients", "clinic",
        "clock", "close", "cloud", "club", "clubs", "cms", "co", "code1", "code2", "codes", "coding", "col",
        "college", "com", "comment", "comments", "commercial", "common", "community", "company", "compare",
        "competition", "complete", "computer", "computers", "concept", "concepts", "config", "configuration",
        "connect", "connection", "console", "contact", "contacts", "content", "contest", "contests", "control",
        "controller", "controls", "cool", "copy", "copyright", "core", "corp", "corporate", "corporation",
        "cost", "count", "counter", "country", "course", "courses", "cp", "cpanel", "create", "creative",
        "credit", "credits", "css1", "css2", "current", "custom", "customer1", "customer2", "customers",
        "customize", "cv", "d1", "d2", "daily", "dashboard", "data", "data1", "data2", "database1", "database2",
        "databases", "date", "dating", "day", "days", "de", "deal", "deals", "debug", "default", "delete",
        "delivery", "department", "departments", "design", "designer", "designers", "desktop", "detail",
        "details", "developer", "developers", "development", "device", "devices", "digital", "dir", "direct",
        "directory", "discount", "discounts", "discussion", "discussions", "disk", "display", "dl", "doc",
        "doctor", "doctors", "document", "documents", "domain", "domains", "down", "download1", "download2",
        "downloads", "draft", "drive", "driver", "drivers", "drop", "e", "early", "east", "easy", "ecommerce",
        "edit", "editor", "education", "educational", "email1", "email2", "emails", "emergency", "employee",
        "employees", "employment", "en", "engine", "engines", "english", "enterprise", "entertainment",
        "entry", "error", "errors", "es", "eu", "europe", "european", "event", "events", "example", "examples",
        "exchange", "exclusive", "exe", "executive", "executives", "exit", "experience", "expert", "experts",
        "explore", "export", "exports", "express", "extension", "extensions", "external", "extra", "extranet",
        "f1", "f2", "facebook", "fact", "facts", "faculty", "fail", "family", "fan", "fans", "faq", "faqs",
        "fast", "favorite", "favorites", "fax", "feature", "features", "feed", "feedback", "feeds", "field",
        "fields", "file1", "file2", "filename", "finance1", "finance2", "financial", "find", "finder", "fire",
        "firewall", "firm", "first", "flash", "flickr", "flow", "folder", "folders", "follow", "font", "fonts",
        "food", "form", "format", "forms", "fortune", "forward", "foto", "fotos", "foundation", "fr", "frame",
        "frames", "framework", "free", "freedom", "freelance", "french", "fresh", "friend", "friends", "front",
        "ftp1", "ftp2", "full", "fun", "function", "functions", "fund", "funds", "future", "g1", "g2", "gallery",
        "game", "games", "gaming", "general", "generate", "generator", "german", "germany", "get", "gift",
        "gifts", "girl", "girls", "give", "global", "go", "goal", "goals", "gold", "good", "google", "gov",
        "government", "gps", "grade", "grades", "graphic", "graphics", "great", "green", "gross", "group",
        "groups", "grow", "growth", "guest", "guests", "guide", "guides", "h1", "h2", "hack", "hacker",
        "hackers", "hall", "hand", "handle", "handler", "hands", "hard", "hardware", "head", "header",
        "headers", "health1", "health2", "healthcare", "heart", "hello", "help1", "help2", "hidden", "high",
        "history", "hit", "hits", "hold", "holder", "holding", "holdings", "home", "homepage", "host",
        "hosting", "hosts", "hot", "hotel", "hotels", "hour", "hours", "house", "how", "hr1", "hr2", "html",
        "http", "https", "hub", "human", "humans", "i18n", "icon", "icons", "id", "idea", "ideas", "identity",
        "image1", "image2", "imaging", "imap1", "imap2", "import", "imports", "in", "inbox", "inc", "include",
        "includes", "income", "index", "india", "indian", "industry", "info1", "info2", "information",
        "input", "insert", "inside", "install", "installation", "instance", "instant", "institute",
        "instruction", "instructions", "insurance", "int", "integration", "intelligence", "interactive",
        "interest", "interests", "interface", "interfaces", "internal", "international", "internet",
        "interview", "interviews", "intranet", "intro", "introduction", "inventory", "invest", "investment",
        "investments", "investor", "investors", "invoice", "invoices", "ip", "ipad", "iphone", "ipod",
        "iso", "issue", "issues", "it", "item", "items", "japan", "japanese", "java", "javascript", "job",
        "jobs", "join", "journal", "journals", "js1", "js2", "json", "jump", "just", "key", "keys", "keyword",
        "keywords", "kid", "kids", "kind", "kit", "kits", "knowledge", "lab", "label", "labels", "labs",
        "land", "landing", "language", "languages", "large", "last", "late", "latest", "launch", "law",
        "laws", "lead", "leader", "leaders", "leadership", "leads", "learn", "learning", "lease", "left",
        "legal", "level", "levels", "lib", "library", "license", "licenses", "life", "light", "limit",
        "limited", "line", "lines", "link", "links", "linux", "list", "listen", "listing", "listings",
        "lists", "live1", "live2", "living", "load1", "load2", "loader", "loading", "loan", "loans",
        "local", "location", "locations", "lock", "locked", "log1", "log2", "login1", "login2", "logo",
        "logos", "logout", "long", "look", "lookup", "loop", "lost", "lot", "love", "low", "ltd", "m1",
        "m2", "mac", "machine", "machines", "magic", "mail1", "mail2", "mailing", "mailman", "main",
        "maintenance", "make", "maker", "makers", "man", "manage", "managed", "management", "manager",
        "managers", "manual", "manuals", "map", "maps", "mark", "market", "marketing", "markets", "master",
        "match", "matches", "material", "materials", "max", "maximum", "mb", "me", "media1", "media2",
        "medical", "medicine", "medium", "meet", "meeting", "meetings", "member1", "member2", "membership",
        "memory", "men", "menu", "menus", "message", "messages", "messaging", "method", "methods",
        "microsoft", "middle", "min", "mind", "minimum", "mirror", "mirrors", "miss", "mission", "mix",
        "mm", "mod", "mode", "model", "models", "modem", "modern", "module", "modules", "money",
        "monitor1", "monitor2", "monitoring", "month", "monthly", "months", "more", "most", "move",
        "movie", "movies", "mp3", "mp4", "msg", "multi", "multimedia", "multiple", "music", "my",
        "mysql1", "mysql2", "name", "named", "names", "national", "native", "natural", "nature", "nav",
        "navigate", "navigation", "near", "net", "network", "networking", "networks", "new1", "new2",
        "news1", "news2", "newsletter", "newsletters", "next", "nice", "night", "no", "node", "nodes",
        "non", "normal", "north", "note", "notes", "nothing", "notice", "notices", "notification",
        "notifications", "notify", "now", "ns3", "ns4", "ns5", "number", "numbers", "o", "object",
        "objects", "office", "offices", "official", "old1", "old2", "on", "once", "one", "online", "only",
        "open", "opera", "operate", "operating", "operation", "operations", "operator", "operators",
        "opinion", "opinions", "option", "options", "or", "oracle", "order", "orders", "org", "organization",
        "organizations", "original", "other", "others", "out", "output", "outside", "over", "overview",
        "own", "owner", "owners", "p", "pack", "package", "packages", "page", "pages", "paid", "panel",
        "panels", "paper", "papers", "parent", "parents", "park", "part", "participate", "participation",
        "particular", "partner1", "partner2", "partners", "partnership", "partnerships", "parts", "party",
        "pass", "password", "passwords", "past", "patch", "patches", "path", "paths", "pay", "payment1",
        "payment2", "payments", "pc", "pdf", "people", "per", "percent", "percentage", "perfect",
        "perform", "performance", "period", "periods", "perl", "person", "personal", "personals",
        "persons", "phone", "phones", "photo", "photos", "php", "pic", "pick", "pics", "picture",
        "pictures", "piece", "pieces", "ping", "place", "places", "plan", "plane", "planes", "planet",
        "planning", "plans", "plant", "plants", "platform", "platforms", "play", "player", "players",
        "please", "plugin", "plugins", "plus", "pm", "point", "points", "policy", "poll", "polls",
        "pool", "pools", "pop1", "pop2", "pop3", "popular", "population", "port", "portal1", "portal2",
        "portfolio", "portfolios", "ports", "position", "positions", "positive", "possible", "post",
        "postal", "posting", "postings", "posts", "power", "powered", "pr", "practice", "practices",
        "pre", "premium", "prepare", "present", "presentation", "presentations", "press", "pretty",
        "prev", "preview", "previous", "price", "prices", "pricing", "primary", "prime", "print",
        "printer", "printers", "printing", "prior", "priority", "privacy", "private", "pro", "probably",
        "problem", "problems", "procedure", "procedures", "process", "processes", "processing",
        "processor", "processors", "produce", "producer", "producers", "product", "production",
        "products", "professional", "professionals", "profile1", "profile2", "profiles", "profit",
        "profits", "program", "programming", "programs", "project", "projects", "promo", "promotion",
        "promotions", "property", "protect", "protected", "protection", "protocol", "protocols",
        "provide", "provider", "providers", "provides", "proxy1", "proxy2", "ps", "public", "publication",
        "publications", "publish", "publisher", "publishers", "publishing", "purchase", "purchases",
        "purchasing", "purpose", "purposes", "put", "python", "q", "quality", "quarter", "quarters",
        "query", "question", "questions", "quick", "quickly", "quote", "quotes", "r", "radio", "random",
        "range", "ranges", "rank", "ranking", "rankings", "ranks", "rapid", "rate", "rates", "rating",
        "ratings", "raw", "re", "reach", "read", "reader", "readers", "reading", "ready", "real",
        "reality", "really", "reason", "reasons", "receive", "recent", "recently", "record", "recording",
        "recordings", "records", "recover", "recovery", "red", "redirect", "redirects", "reduce",
        "ref", "refer", "reference", "references", "referral", "referrals", "referred", "refresh",
        "region", "regional", "regions", "register", "registered", "registration", "registrations",
        "regular", "related", "relation", "relations", "relationship", "relationships", "relative",
        "relatives", "release", "releases", "relevant", "reliable", "religion", "religious", "remain",
        "remember", "remind", "reminder", "reminders", "remote1", "remote2", "remove", "rent",
        "rental", "rentals", "repair", "repairs", "repeat", "replace", "replacement", "replacements",
        "reply", "report", "reporting", "reports", "represent", "representative", "representatives",
        "represents", "request", "requests", "require", "required", "requirement", "requirements",
        "requires", "research", "reserve", "reserved", "reserves", "reset", "resize", "resolution",
        "resolve", "resource", "resources", "respond", "response", "responses", "responsibility",
        "responsible", "rest", "restore", "result", "results", "resume", "resumes", "retail", "return",
        "returns", "review", "reviews", "right", "rights", "ring", "risk", "risks", "road", "roads",
        "robot", "robots", "role", "roles", "roll", "room", "rooms", "root", "round", "route", "router",
        "routers", "routes", "routing", "row", "rows", "rss", "rule", "rules", "run", "running", "runs",
        "safe", "safety", "sale", "sales", "same", "sample", "samples", "save", "saving", "savings",
        "scale", "scan", "scanner", "scanners", "scanning", "scans", "schedule", "scheduled",
        "schedules", "scheduling", "scheme", "schemes", "school", "schools", "science", "sciences",
        "scientific", "scope", "score", "scores", "screen", "screening", "screens", "script", "scripting",
        "scripts", "sdk", "se", "search1", "search2", "season", "seasons", "sec", "second", "secondary",
        "seconds", "secret", "secrets", "section", "sections", "sector", "sectors", "secure1", "secure2",
        "security", "see", "seed", "seek", "seem", "seems", "select", "selected", "selection",
        "selections", "self", "sell", "seller", "sellers", "selling", "sells", "semi", "send", "senior",
        "seniors", "sense", "sent", "series", "serious", "serve", "server1", "server2", "servers",
        "service1", "service2", "services", "serving", "session", "sessions", "set", "setting",
        "settings", "setup", "several", "sex", "sexual", "share", "shared", "shares", "sharing",
        "shell", "shift", "ship", "shipping", "shirt", "shirts", "shock", "shop1", "shop2", "shopping",
        "shops", "short", "show", "showing", "shown", "shows", "side", "sides", "sign", "signal",
        "signals", "signing", "signs", "signup", "similar", "simple", "simply", "since", "single",
        "site", "sites", "sitting", "situation", "situations", "six", "size", "sizes", "skill", "skills",
        "skin", "skins", "sky", "small", "smart", "smile", "smtp1", "smtp2", "sms", "snap", "snapshot",
        "snapshots", "so", "soap", "social", "society", "soft", "software", "solar", "sold", "sole",
        "solid", "solution", "solutions", "solve", "some", "someone", "something", "sometimes",
        "somewhere", "son", "song", "songs", "soon", "sort", "sorts", "sound", "sounds", "source",
        "sources", "south", "southern", "space", "spaces", "spam", "span", "speak", "speaker",
        "speakers", "speaking", "speaks", "special", "specialist", "specialists", "specially",
        "specials", "species", "specific", "specifically", "specification", "specifications",
        "specified", "specify", "speed", "speeds", "spell", "spelling", "spend", "spending", "spent",
        "spirit", "spiritual", "split", "sport", "sports", "spot", "spots", "spread", "spring", "sql",
        "square", "squares", "ssl1", "ssl2", "stable", "stack", "staff", "stage", "stages", "staging1",
        "staging2", "standard", "standards", "star", "start", "starting", "starts", "startup", "state",
        "statement", "statements", "states", "static1", "static2", "station", "stations", "statistics",
        "stats1", "stats2", "status1", "status2", "stay", "step", "steps", "stick", "still", "stock",
        "stocks", "stone", "stones", "stop", "storage", "store1", "store2", "stores", "stories",
        "storm", "story", "straight", "strange", "stranger", "strangers", "strategy", "stream1",
        "stream2", "streaming", "streams", "street", "streets", "strength", "stress", "string",
        "strings", "strip", "strong", "structure", "structures", "student", "students", "studio",
        "studios", "study", "stuff", "stupid", "style", "styles", "sub1", "sub2", "subject", "subjects",
        "submit", "subscription", "subscriptions", "subsequent", "substance", "substances",
        "substantial", "substitute", "substitutes", "success", "successful", "successfully",
        "such", "sudden", "suddenly", "sufficient", "sugar", "suggest", "suggested", "suggestion",
        "suggestions", "suggests", "suit", "suitable", "suite", "suites", "suits", "sum", "summary",
        "summer", "sun", "sunday", "super", "superior", "supervision", "supervisor", "supervisors",
        "supplier", "suppliers", "supplies", "supply", "support1", "support2", "supported",
        "supporting", "supports", "suppose", "supposed", "sure", "surely", "surface", "surfaces",
        "surgery", "surprise", "surprised", "surprising", "surprisingly", "survey", "surveys",
        "survival", "survive", "surviving", "survivor", "survivors", "suspect", "suspected",
        "suspects", "suspend", "suspended", "suspension", "suspicious", "sustain", "sustainable",
        "sustained", "sustaining", "swap", "sweet", "switch", "switches", "switching", "symbol",
        "symbols", "sync", "syndicate", "syndicates", "syndrome", "syndromes", "syntax", "sys",
        "system", "systems", "table", "tables", "tablet", "tablets", "tag", "tags", "take", "taken",
        "takes", "taking", "talk", "talking", "talks", "tall", "tank", "tanks", "tap", "tape", "tapes",
        "target", "targets", "task", "tasks", "taste", "tastes", "tax", "taxes", "taxi", "tea", "teach",
        "teacher", "teachers", "teaches", "teaching", "team", "teams", "tech", "technical",
        "technician", "technicians", "technique", "techniques", "technologies", "technology", "teen",
        "teens", "telephone", "telephones", "television", "tell", "telling", "tells", "temp", "template",
        "templates", "temporary", "ten", "tenant", "tenants", "tend", "tender", "tenders", "tends",
        "term", "terminal", "terminals", "terms", "terrible", "territory", "terror", "terrorism",
        "terrorist", "terrorists", "test1", "test2", "testing", "tests", "text", "texts", "than",
        "thank", "thanks", "that", "the", "their", "them", "theme", "themes", "themselves", "then",
        "theory", "there", "therefore", "these", "they", "thick", "thin", "thing", "things", "think",
        "thinking", "thinks", "third", "thirty", "this", "those", "though", "thought", "thoughts",
        "thousand", "thousands", "thread", "threads", "threat", "threats", "three", "threw",
        "through", "throughout", "throw", "thrown", "throws", "thumb", "thumbs", "thus", "ticket",
        "tickets", "tie", "tied", "ties", "tight", "till", "time", "timeline", "timelines", "timer",
        "timers", "times", "timing", "tiny", "tip", "tips", "title", "titles", "to", "tobacco", "today",
        "together", "told", "toll", "tomorrow", "tone", "tones", "tongue", "tongues", "tonight",
        "too", "took", "tool", "toolbar", "toolbars", "toolkit", "toolkits", "tools", "top", "topic",
        "topics", "tops", "total", "totally", "totals", "touch", "touched", "touches", "touching",
        "tough", "tour", "touring", "tours", "toward", "towards", "town", "towns", "toy", "toys",
        "track", "tracking", "tracks", "trade", "trades", "trading", "tradition", "traditional",
        "traditionally", "traditions", "traffic", "train", "trained", "training", "trains", "transfer",
        "transfers", "transform", "transformation", "transformations", "transformed", "transforms",
        "transit", "transition", "transitions", "translate", "translated", "translation", "translations",
        "translator", "translators", "translates", "transmission", "transmissions", "transmit",
        "transmitted", "transmitting", "transport", "transportation", "transported", "transporting",
        "transports", "trap", "trapped", "traps", "trash", "travel", "traveled", "traveling",
        "travels", "treat", "treated", "treating", "treatment", "treatments", "treats", "tree",
        "trees", "trend", "trends", "trial", "trials", "tribe", "tribes", "trick", "tricks", "tried",
        "tries", "trip", "trips", "trouble", "troubles", "truck", "trucks", "true", "truly", "trust",
        "trusted", "trusts", "truth", "truths", "try", "trying", "tube", "tubes", "tune", "tunes",
        "tunnel", "tunnels", "turn", "turned", "turning", "turns", "tv", "twelve", "twenty", "twice",
        "twin", "twins", "twist", "twisted", "twists", "two", "type", "types", "typical", "typically",
        "ugly", "uk", "ultimate", "ultimately", "ultra", "unable", "unaware", "uncertain",
        "uncertainty", "uncle", "under", "understand", "understanding", "understands",
        "understood", "undertake", "undertaken", "undertaking", "undertakings", "undertakes",
        "unexpected", "unexpectedly", "unfortunately", "uniform", "uniforms", "union", "unions",
        "unique", "unit", "united", "units", "unity", "universal", "universe", "universities",
        "university", "unix", "unknown", "unless", "unlike", "unlikely", "unlimited", "unlock",
        "unlocked", "unlocks", "unnecessary", "unofficial", "unpleasant", "unpopular", "unreasonable",
        "unrelated", "unsafe", "unsuccessful", "until", "unusual", "unusually", "unwanted",
        "unwilling", "up", "update", "updated", "updates", "updating", "upgrade", "upgraded",
        "upgrades", "upgrading", "upload1", "upload2", "uploaded", "uploading", "uploads", "upon",
        "upper", "ups", "urban", "urge", "urged", "urges", "urging", "urgent", "url", "urls", "us",
        "usa", "usage", "use", "used", "useful", "useless", "user1", "user2", "username", "usernames",
        "uses", "using", "usual", "usually", "utility", "utils", "vacation", "vacations", "valid",
        "validate", "validation", "validity", "valley", "valleys", "valuable", "value", "valued",
        "values", "van", "vans", "variable", "variables", "variation", "variations", "varied",
        "varies", "variety", "various", "vary", "varying", "vast", "vector", "vectors", "vehicle",
        "vehicles", "vendor1", "vendor2", "vendors", "venture", "ventures", "version", "versions",
        "versus", "very", "via", "victim", "victims", "video1", "video2", "videos", "view", "viewed",
        "viewer", "viewers", "viewing", "views", "village", "villages", "violation", "violations",
        "violence", "violent", "virtual", "virtually", "virus", "viruses", "visa", "visas", "visible",
        "vision", "visions", "visit", "visited", "visiting", "visitor", "visitors", "visits", "visual",
        "vital", "voice1", "voice2", "voices", "volume", "volumes", "volunteer", "volunteers",
        "vote", "voted", "voter", "voters", "votes", "voting", "vs", "vulnerable", "wage", "wages",
        "wait", "waited", "waiting", "waits", "wake", "walk", "walked", "walking", "walks", "wall",
        "walls", "want", "wanted", "wanting", "wants", "war", "ward", "wards", "warm", "warn",
        "warned", "warning", "warnings", "warns", "wars", "was", "wash", "waste", "wasted",
        "wastes", "wasting", "watch", "watched", "watches", "watching", "water", "waters", "wave",
        "waves", "way", "ways", "we", "weak", "weakness", "weaknesses", "wealth", "wealthy",
        "weapon", "weapons", "wear", "wearing", "wears", "weather", "web", "web1", "web2",
        "webmail1", "webmail2", "webpage", "webpages", "website", "websites", "wedding",
        "weddings", "week", "weekend", "weekends", "weekly", "weeks", "weight", "weights",
        "welcome", "welcomed", "welcomes", "welcoming", "welfare", "well", "went", "were", "west",
        "western", "what", "whatever", "wheel", "wheels", "when", "whenever", "where", "whereas",
        "wherever", "whether", "which", "whichever", "while", "whilst", "white", "who", "whoever",
        "whole", "whom", "whose", "why", "wide", "widely", "wider", "widespread", "width",
        "widths", "wife", "wild", "will", "willing", "win", "wind", "window", "windows", "winds",
        "wine", "wines", "wing", "wings", "winner", "winners", "winning", "wins", "winter",
        "winters", "wire", "wired", "wireless", "wires", "wiring", "wise", "wish", "wished",
        "wishes", "wishing", "with", "withdraw", "withdrawal", "withdrawals", "withdrew", "within",
        "without", "witness", "witnesses", "woman", "women", "won", "wonder", "wondered",
        "wonderful", "wondering", "wonders", "wood", "wooden", "woods", "wool", "word", "words",
        "work", "worked", "worker", "workers", "working", "works", "workshop", "workshops",
        "world", "worlds", "worldwide", "worn", "worried", "worries", "worry", "worrying",
        "worse", "worst", "worth", "would", "write", "writer", "writers", "writes", "writing",
        "writings", "written", "wrong", "wrote", "xml", "yard", "yards", "yeah", "year", "yearly",
        "years", "yellow", "yes", "yesterday", "yet", "yield", "yields", "you", "young", "younger",
        "youngest", "your", "yours", "yourself", "youth", "zone", "zones", "zoom"
    ]
    
    # Initialize fresh found list for each scan
    found = []
    
    def check_subdomain(sub):
        subdomain = f"{sub}.{target}"
        try:
            # DNS resolution check
            socket.gethostbyname(subdomain)
            
            # HTTP check
            for protocol in ['https', 'http']:
                try:
                    url = f"{protocol}://{subdomain}"
                    r = requests.get(url, timeout=2, allow_redirects=False)
                    if r.status_code < 500:
                        found.append({
                            "subdomain": subdomain,
                            "url": url,
                            "status": r.status_code,
                            "protocol": protocol
                        })
                        break
                except:
                    continue
        except:
            pass
    
    # Use threading for faster scanning
    with ThreadPoolExecutor(max_workers=30) as executor:
        executor.map(check_subdomain, subdomains)
    
    if found:
        # Categorize by status
        active = [f for f in found if f['status'] == 200]
        redirects = [f for f in found if f['status'] in [301, 302]]
        errors = [f for f in found if f['status'] >= 400]
        
        result = f"""
══════════════════════════════════════════════════
🔍 SUBDOMAIN ENUMERATION REPORT
══════════════════════════════════════════════════
🎯 Target Domain: {target}
📊 Total Tested: {len(subdomains)} subdomains
✅ Found: {len(found)} active subdomains

🟢 ACTIVE SUBDOMAINS ({len(active)} found):
"""
        for sub in active:
            result += f"   ✓ {sub['subdomain']} - {sub['url']}\n"
        
        if redirects:
            result += f"\n🟡 REDIRECTING SUBDOMAINS ({len(redirects)} found):\n"
            for sub in redirects:
                result += f"   ➤ {sub['subdomain']} - {sub['url']} (Status: {sub['status']})\n"
        
        if errors:
            result += f"\n🔴 ERROR/BLOCKED SUBDOMAINS ({len(errors)} found):\n"
            for sub in errors:
                result += f"   ✗ {sub['subdomain']} - {sub['url']} (Status: {sub['status']})\n"
        
        result += "\n" + "═" * 50 + "\n"
        return result
    else:
        return f"""
══════════════════════════════════════════════════
🔍 SUBDOMAIN ENUMERATION REPORT
══════════════════════════════════════════════════
🎯 Target Domain: {target}
📊 Total Tested: {len(subdomains)} subdomains
❌ Result: No active subdomains found

📝 Note: This doesn't mean subdomains don't exist.
         Try using specialized tools like Subfinder or Amass for deeper enumeration.
══════════════════════════════════════════════════
"""
