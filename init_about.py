from app import app, db, About

with app.app_context():
    # Create the database and tables
    db.create_all()

    # Add the about data as individual cards, grouped by category
    abouts = [
        # Professional
        {
            "title": "Professional",
            "content": "My professional background and expertise",
            "icon": "Briefcase",
            "category": "Professional"
        },
        {
            "title": "Introduction",
            "content": "I’m a <span class='font-semibold text-indigo-600 dark:text-indigo-400'>Backend Developer</span> and <span class='font-semibold text-indigo-600 dark:text-indigo-400'>AI Systems Engineer</span> focused on building scalable, secure, and production-ready applications. My expertise spans backend API design, database architecture, testing, and AI/ML integration.",
            "icon": "User",
            "category": "Professional"
        },
        {
            "title": "Services",
            "content": "Backend development, AI integration, system optimization, and technical consulting.",
            "icon": "Briefcase",
            "category": "Professional"
        },
        {
            "title": "Goal",
            "content": "To build smarter, self-improving systems that bridge human creativity with machine intelligence.",
            "icon": "Target",
            "category": "Professional"
        },
        # Personal Values
        {
            "title": "Personal Values",
            "content": "My core values and motivations",
            "icon": "Heart",
            "category": "Personal Values"
        },
        {
            "title": "Passion",
            "content": "I’m passionate about developing <span class='font-semibold'>self-optimizing environments</span> that bridge human creativity with machine intelligence.",
            "icon": "Heart",
            "category": "Personal Values"
        },
        {
            "title": "Vision",
            "content": "I design intelligent, modular systems where agents, services, and automation pipelines integrate seamlessly to deliver efficient, autonomous performance. My work emphasizes structure, scalability, and innovation — ensuring efficient workflows and high-quality results.",
            "icon": "Eye",
            "category": "Personal Values"
        },
        # Interests & Hobbies
        {
            "title": "Interests & Hobbies",
            "content": "My personal interests and leisure activities",
            "icon": "BookOpen",
            "category": "Interests & Hobbies"
        },
        {
            "title": "Reading",
            "content": "I enjoy <span class='font-semibold'>reading</span> to expand my knowledge and perspectives.",
            "icon": "BookOpen",
            "category": "Interests & Hobbies"
        },
        {
            "title": "Hiking",
            "content": "Exploring nature through <span class='font-semibold'>hiking</span> helps me recharge and find inspiration.",
            "icon": "Mountain",
            "category": "Interests & Hobbies"
        },
        {
            "title": "Solitude",
            "content": "Spending time in <span class='font-semibold'>solitude</span> allows me to reflect and generate new ideas.",
            "icon": "Moon",
            "category": "Interests & Hobbies"
        },
        # Research & Innovation
        {
            "title": "Research & Innovation",
            "content": "My research interests and innovative pursuits",
            "icon": "Zap",
            "category": "Research & Innovation"
        },
        {
            "title": "AI Research",
            "content": "I’m deeply interested in <span class='font-semibold'>AI research</span>, experimenting with new technologies and gadgets.",
            "icon": "Zap",
            "category": "Research & Innovation"
        },
        {
            "title": "Open Source",
            "content": "Contributing to <span class='font-semibold'>open-source</span> projects is a way to give back to the community.",
            "icon": "Github",
            "category": "Research & Innovation"
        },
        {
            "title": "Tech & Defense Concepts",
            "content": "I love brainstorming concepts that could transform the <span class='font-semibold'>tech and defense industry</span> — such as drone swarm management, unmanned systems, and anti-swarm solutions.",
            "icon": "Shield",
            "category": "Research & Innovation"
        },
        {
            "title": "Personal AI",
            "content": "I’m passionate about making <span class='font-semibold'>personal AI</span> accessible to everyone, pushing toward safe, evolving, self-learning AI that grows and reasons like a human mind.",
            "icon": "Bot",
            "category": "Research & Innovation"
        },
        {
            "title": "Mathematics",
            "content": "When I’m not building or researching, you’ll find me exploring the beauty of <span class='font-semibold'>mathematics</span>.",
            "icon": "Calculator",
            "category": "Research & Innovation"
        }
    ]

    for about_data in abouts:
        about = About(title=about_data["title"], content=about_data["content"], icon=about_data.get("icon"), category=about_data.get("category"))
        db.session.add(about)

    db.session.commit()

    print("About data added successfully!")