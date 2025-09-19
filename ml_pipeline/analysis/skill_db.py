# =====================================================================================
# DEFINITIVE "ENCYCLOPEDIC" SKILL DATABASE v5
# This version includes a vastly expanded list of specific networking protocols.
# =====================================================================================

# --- Operating Systems ---
OPERATING_SYSTEMS = [
    "windows", "windows server", "windows xp", "windows 7", "windows 10", "windows 11",
    "linux", "ubuntu", "debian", "centos", "red hat", "rhel", "fedora", "arch linux", "suse",
    "macos", "mac os x", "osx",
    "unix", "solaris", "aix", "hp-ux",
    "android", "ios",
    "bsd", "freebsd", "openbsd",
    "vmware", "vsphere", "esxi", "virtualbox", "hyper-v", "kvm",
]

# --- Core Technical & Programming Skills ---
TECHNICAL_SKILLS = [
    # Programming Languages
    "python", "java", "c", "c++", "c#", "javascript", "js", "typescript", "ts", "php", "ruby", "go", "golang", "swift", 
    "kotlin", "rust", "scala", "perl", "r", "matlab", "lua", "groovy", "haskell", "elixir",
    "clojure", "dart", "objective-c", "f#", "vba", "bash", "powershell", "shell scripting",
    "assembly", "cobol", "fortran", "lisp", "prolog", "pascal", "delphi", "abap", "verilog", "vhdl",

    # Web Development (Frontend)
    "html", "html5", "css", "css3", "sass", "scss", "less", "react", "react.js", "angular", "angular.js", "vue", "vue.js", "svelte", 
    "jquery", "bootstrap", "tailwindcss", "webpack", "babel", "vite", "gatsby", "next.js", "redux", "mobx", "rxjs",
    "ember.js", "backbone.js", "three.js", "d3.js", "webgl", "webrtc", "pwa", "progressive web app",

    # Web Development (Backend)
    "node.js", "express", "express.js", "django", "flask", "fastapi", "ruby on rails", "asp.net", ".net", ".net core", "blazor",
    "laravel", "symfony", "spring", "spring boot", "ktor", "phoenix", "graphql", "apollo", "hibernate", "maven", "gradle", "npm", "yarn",

    # Database Technologies
    "sql", "mysql", "postgresql", "postgres", "sqlite", "microsoft sql server", "ms sql", "oracle", "oracle database", "pl/sql",
    "nosql", "mongodb", "redis", "cassandra", "couchbase", "couchdb", "neo4j", "firebase", "firestore", "rethinkdb",
    "dynamodb", "elasticsearch", "mariadb", "influxdb", "prometheus", "cockroachdb", "janusgraph", "arangodb", "prisma", "sqlalchemy",

    # Mobile Development
    "android development", "ios development", "swiftui", "uikit", "react native", "flutter", "xamarin", "ionic", "cordova",

    # General Concepts
    "rest", "restful apis", "apis", "api", "microservices", "serverless", "web sockets", "soap", "object-oriented programming", "oop",
    "functional programming", "data structures", "algorithms", "software development life cycle", "sdlc",
    "software architecture", "design patterns", "version control", "git", "github", "gitlab", "bitbucket", "svn", "subversion", "tdd", "bdd",
]

# --- Data Science, Machine Learning & AI ---
DATA_AI_SKILLS = [
    "machine learning", "ml", "deep learning", "dl", "natural language processing", "nlp", "computer vision", "cv",
    "data analysis", "data analytics", "data science", "data engineering", "data modeling", "data mining",
    "data visualization", "statistical analysis", "quantitative analysis", "a/b testing", "exploratory data analysis", "eda",
    "etl", "elt", "data governance", "data quality", "data warehousing", "big data", "recommender systems", "time series analysis",

    # Frameworks & Libraries
    "tensorflow", "pytorch", "keras", "scikit-learn", "sklearn", "pandas", "numpy", "scipy", "matplotlib",
    "seaborn", "plotly", "opencv", "spacy", "nltk", "hugging face", "transformers", "xgboost", "lightgbm", "catboost", "theano",

    # Big Data & Data Engineering
    "apache spark", "spark", "pyspark", "hadoop", "hdfs", "mapreduce", "hive", "pig", "kafka", "flink", "presto", "dbt",
    "airflow", "luigi", "dagster", "databricks", "snowflake", "redshift", "bigquery", "teradata",
]

# --- Cloud Platforms & Services ---
CLOUD_PLATFORMS = [
    # Platforms
    "amazon web services", "aws", "microsoft azure", "azure", "google cloud platform", "gcp",
    "heroku", "digitalocean", "linode", "oracle cloud", "oci", "ibm cloud", "alibaba cloud", "vmware", "openstack",

    # AWS Services
    "ec2", "s3", "rds", "lambda", "beanstalk", "vpc", "iam", "eks", "ecs", "sagemaker", "dynamodb", "sns", "sqs",
    "cloudformation", "cloudwatch", "route 53", "api gateway", "elasticache", "cloudfront", "glue", "athena", "kinesis",
    "cognito", "fargate", "aurora", "documentdb", "glacier", "ebs", "efs", "kms", "secrets manager", "step functions",

    # Azure Services
    "azure virtual machines", "azure vm", "blob storage", "azure functions", "azure kubernetes service", "aks", "azure sql database",
    "cosmos db", "azure devops", "logic apps", "event hubs", "azure active directory", "azure ad", "key vault", "api management",
    "azure synapse analytics", "azure data factory",

    # GCP Services
    "google compute engine", "gce", "cloud storage", "cloud functions", "google kubernetes engine", "gke", "bigquery", "pub/sub",
    "cloud spanner", "cloud sql", "cloud run", "anthos", "dataflow", "dataproc", "looker",

    # DevOps & CI/CD
    "devops", "ci/cd", "continuous integration", "continuous deployment", "iac", "infrastructure as code",
    "docker", "kubernetes", "k8s", "helm", "jenkins", "gitlab ci", "github actions", "circleci", "teamcity",
    "travis ci", "ansible", "puppet", "chef", "terraform", "vagrant", "argo cd", "sonarqube", "artifactory", "nexus",

    # Monitoring & Observability
    "prometheus", "grafana", "datadog", "new relic", "splunk", "elk stack", "logstash", "kibana", "jaeger", "opentelemetry",
]

# --- Business, Analytical & Soft Skills ---
BUSINESS_SKILLS = [
    "problem-solving", "critical thinking", "business analysis", "business intelligence", "bi",
    "market research", "strategic planning", "financial modeling", "forecasting", "budgeting",
    "risk management", "swot analysis", "requirements gathering", "user stories", "use case", "uat", "user acceptance testing",
    "product roadmap", "competitive analysis", "key performance indicators", "kpi", "okr", "six sigma", "lean", "pmp", "prince2",

    "communication", "teamwork", "leadership", "collaboration", "time management", "task management",
    "project management", "agile", "scrum", "kanban", "product management", "stakeholder management",
    "mentoring", "negotiation", "public speaking", "adaptability", "creativity", "emotional intelligence",
    "conflict resolution", "decision making", "client relations", "customer relationship management", "crm",
]

# --- Software, Tools & Platforms (By Domain) ---
TOOLS_AND_PLATFORMS = [
    # Project Management & Collaboration
    "jira", "confluence", "trello", "asana", "monday.com", "slack", "microsoft teams", "servicenow", "rally", "miro",

    # BI & Visualization
    "tableau", "power bi", "qlik", "qlik sense", "looker", "google data studio", "sisense", "domo", "microstrategy",

    # CRM & ERP Platforms
    "salesforce", "salesforce sales cloud", "salesforce service cloud", "salesforce marketing cloud",
    "apex", "visualforce", "lightning web components", "lwc", "soql",
    "sap", "sap s/4hana", "sap erp", "oracle erp", "netsuite", "microsoft dynamics 3d", "hubspot", "zoho crm",

    # Design & Prototyping
    "figma", "sketch", "adobe xd", "invision", "zeplin", "adobe creative suite", "balsamiq",
    "photoshop", "illustrator", "indesign", "premiere pro", "after effects", "blender", "canva",

    # Engineering & CAD
    "autocad", "solidworks", "revit", "catia", "ansys",

    # Game Development
    "unity", "unreal engine", "cryengine",

    # General Office & Productivity
    "microsoft office", "microsoft excel", "microsoft word", "microsoft powerpoint", "microsoft outlook", "sharepoint",
    "google workspace", "google sheets", "google docs", "google slides",

    # Development Environments & Tools
    "visual studio code", "vscode", "visual studio", "intellij idea", "pycharm", "eclipse", "sublime text", "atom", "vim", "neovim",
    "postman", "swagger", "openapi", "insomnia", "jupyter", "jupyter notebook", "google colab",

    # Marketing & Analytics
    "google analytics", "adobe analytics", "google tag manager", "semrush", "ahrefs", "mailchimp", "marketo", "pardot", "mixpanel",
]

# --- Cybersecurity & Networking ---
CYBERSECURITY_NETWORKING = [
    # Cybersecurity Concepts & Tools
    "cybersecurity", "information security", "infosec", "network security", "penetration testing", "pentesting", "ethical hacking",
    "vulnerability assessment", "siem", "firewalls", "cryptography", "iam", "identity and access management", "sso", "oauth",
    "wireshark", "metasploit", "nmap", "burp suite", "owasp", "iso 27001", "soc", "gdpr", "pci dss", "hipaa",

    # Networking Protocols & Concepts
    "networking", "osi model", "tcp/ip", "udp", "http", "httpsd", "ftp", "sftp", "ssh", "telnet", "smtp", "pop3", "imap",
    "dns", "dhcp", "snmp", "ldap", "rdp", "vpn", "load balancing", "routing", "switching", "vlan", "arp",
    "bgp", "ospf", "eigrp", "rip", "ipsec", "ssl", "tls", "sip", "rtp",
]

# =====================================================================================
# COMBINE ALL SKILLS INTO A SINGLE, UNIFIED, AND DE-DUPLICATED SET
# =====================================================================================
ALL_SKILLS = set(
    [skill.lower() for skill in 
        OPERATING_SYSTEMS +
        TECHNICAL_SKILLS + 
        DATA_AI_SKILLS + 
        CLOUD_PLATFORMS +
        BUSINESS_SKILLS +
        TOOLS_AND_PLATFORMS +
        CYBERSECURITY_NETWORKING
    ]
)

print(f"[SKILL DB] Definitive skill database loaded with {len(ALL_SKILLS)} unique skills.")