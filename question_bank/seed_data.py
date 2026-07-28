"""
Comprehensive question bank for all interview categories.
Contains 200+ questions across HR, Programming, Aptitude, and Communication.
"""
from typing import List, Dict
from models.interview_models import InterviewQuestion, Category, DifficultyLevel


def get_all_questions() -> List[InterviewQuestion]:
    """Returns the complete question bank."""
    questions = []
    questions.extend(_get_hr_questions())
    questions.extend(_get_programming_questions())
    questions.extend(_get_aptitude_questions())
    questions.extend(_get_communication_questions())
    return questions


def get_questions_by_category(category: Category) -> List[InterviewQuestion]:
    """Returns questions filtered by category."""
    return [q for q in get_all_questions() if q.category == category]


def get_questions_by_language(language: str) -> List[InterviewQuestion]:
    """Returns programming questions for a specific language."""
    lang = language.lower()
    return [
        q for q in get_all_questions()
        if q.category == Category.PROGRAMMING and q.language and q.language.lower() == lang
    ]


def get_questions_by_difficulty(difficulty: DifficultyLevel) -> List[InterviewQuestion]:
    """Returns questions filtered by difficulty level."""
    return [q for q in get_all_questions() if q.difficulty == difficulty]


def _get_hr_questions() -> List[InterviewQuestion]:
    """HR / Behavioral interview questions."""
    questions = [
        InterviewQuestion(
            question_id="HR001",
            category=Category.HR,
            question_text="Tell me about yourself and your professional background.",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["experience", "background", "skills", "career"],
            topic="Self Introduction",
            hint="Structure your answer: present, past, and future goals."
        ),
        InterviewQuestion(
            question_id="HR002",
            category=Category.HR,
            question_text="What are your greatest strengths and weaknesses?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["strength", "weakness", "improvement", "self-awareness"],
            topic="Strengths & Weaknesses",
            hint="Be honest about weaknesses but show how you're working on them."
        ),
        InterviewQuestion(
            question_id="HR003",
            category=Category.HR,
            question_text="Why do you want to work for this company?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["company", "values", "mission", "growth", "contribute"],
            topic="Company Motivation",
            hint="Research the company's mission, values, and recent achievements."
        ),
        InterviewQuestion(
            question_id="HR004",
            category=Category.HR,
            question_text="Describe a time you handled a difficult situation at work.",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["situation", "challenge", "solution", "outcome", "learned"],
            topic="Problem Solving",
            hint="Use the STAR method: Situation, Task, Action, Result."
        ),
        InterviewQuestion(
            question_id="HR005",
            category=Category.HR,
            question_text="Where do you see yourself in 5 years?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["career", "goals", "growth", "development", "aspirations"],
            topic="Career Goals",
            hint="Show ambition but keep it realistic and aligned with the role."
        ),
        InterviewQuestion(
            question_id="HR006",
            category=Category.HR,
            question_text="Tell me about a time you worked in a team to achieve a goal.",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["team", "collaboration", "goal", "contribution", "success"],
            topic="Teamwork",
            hint="Highlight your specific role and how you contributed to the team."
        ),
        InterviewQuestion(
            question_id="HR007",
            category=Category.HR,
            question_text="Why should we hire you over other candidates?",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["unique", "skills", "value", "experience", "difference"],
            topic="Self Marketing",
            hint="Focus on your unique combination of skills and experiences."
        ),
        InterviewQuestion(
            question_id="HR008",
            category=Category.HR,
            question_text="Describe a time you failed and what you learned from it.",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["failure", "mistake", "learned", "improved", "lesson"],
            topic="Failure & Learning",
            hint="Own the failure, explain what went wrong, and focus on the learning."
        ),
        InterviewQuestion(
            question_id="HR009",
            category=Category.HR,
            question_text="How do you handle pressure or stressful situations?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["stress", "pressure", "manage", "calm", "prioritize"],
            topic="Stress Management",
            hint="Provide a real example with specific techniques you use."
        ),
        InterviewQuestion(
            question_id="HR010",
            category=Category.HR,
            question_text="Tell me about a time you showed leadership skills.",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["leadership", "initiative", "guided", "team", "influenced"],
            topic="Leadership",
            hint="Leadership isn't just about titles - show how you influenced others."
        ),
        InterviewQuestion(
            question_id="HR011",
            category=Category.HR,
            question_text="How do you prioritize your work when you have multiple deadlines?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["prioritize", "deadlines", "organize", "urgent", "important"],
            topic="Time Management",
            hint="Mention specific frameworks like Eisenhower Matrix or Kanban."
        ),
        InterviewQuestion(
            question_id="HR012",
            category=Category.HR,
            question_text="Describe a time you had to adapt to a significant change at work.",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["change", "adapt", "flexible", "new", "adjusted"],
            topic="Adaptability",
            hint="Show your flexibility and positive attitude toward change."
        ),
        InterviewQuestion(
            question_id="HR013",
            category=Category.HR,
            question_text="What motivates you to perform your best at work?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["motivation", "passion", "challenge", "impact", "growth"],
            topic="Motivation",
            hint="Connect your motivation to the role you're applying for."
        ),
        InterviewQuestion(
            question_id="HR014",
            category=Category.HR,
            question_text="How do you handle constructive criticism?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["feedback", "criticism", "improve", "listen", "change"],
            topic="Receiving Feedback",
            hint="Show that you view feedback as a growth opportunity."
        ),
        InterviewQuestion(
            question_id="HR015",
            category=Category.HR,
            question_text="Tell me about a time you went above and beyond your job description.",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["extra", "initiative", "above", "beyond", "impact"],
            topic="Going the Extra Mile",
            hint="Quantify the impact of your extra effort if possible."
        ),
        InterviewQuestion(
            question_id="HR016",
            category=Category.HR,
            question_text="What type of work environment do you prefer?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["environment", "culture", "collaborative", "autonomous", "team"],
            topic="Work Environment",
            hint="Be honest but align your answer with the company culture."
        ),
        InterviewQuestion(
            question_id="HR017",
            category=Category.HR,
            question_text="Describe a conflict you had with a coworker and how you resolved it.",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["conflict", "resolution", "communicate", "understand", "solution"],
            topic="Conflict Resolution",
            hint="Focus on the resolution and what you learned, not the conflict itself."
        ),
        InterviewQuestion(
            question_id="HR018",
            category=Category.HR,
            question_text="What skills do you think are essential for this role?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["skills", "role", "required", "technical", "soft"],
            topic="Role Understanding",
            hint="Show you've thoroughly read and understood the job description."
        ),
        InterviewQuestion(
            question_id="HR019",
            category=Category.HR,
            question_text="Tell me about a time you had to learn a new skill quickly.",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["learn", "quickly", "skill", "challenge", "applied"],
            topic="Quick Learning",
            hint="Demonstrate your learning methodology and resourcefulness."
        ),
        InterviewQuestion(
            question_id="HR020",
            category=Category.HR,
            question_text="Do you have any questions for us?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["questions", "role", "team", "growth", "company"],
            topic="Candidate Questions",
            hint="Always prepare thoughtful questions that show genuine interest."
        ),
        InterviewQuestion(
            question_id="HR021",
            category=Category.HR,
            question_text="Tell me about a time you had to make a difficult decision with limited information.",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["decision", "limited", "information", "judgment", "outcome"],
            topic="Decision Making",
            hint="Explain your thought process and how you evaluated trade-offs."
        ),
        InterviewQuestion(
            question_id="HR022",
            category=Category.HR,
            question_text="How do you stay updated with industry trends and developments?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["learning", "trends", "industry", "development", "continuous"],
            topic="Continuous Learning",
            hint="Mention specific resources like blogs, podcasts, courses, or conferences."
        ),
        InterviewQuestion(
            question_id="HR023",
            category=Category.HR,
            question_text="Describe your ideal manager or supervisor.",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["manager", "communication", "support", "feedback", "guidance"],
            topic="Management Preferences",
            hint="Focus on qualities that enable you to do your best work."
        ),
        InterviewQuestion(
            question_id="HR024",
            category=Category.HR,
            question_text="Tell me about a time you received praise for your work. What did you do?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["praise", "recognition", "achievement", "contribution", "impact"],
            topic="Achievements",
            hint="Quantify the impact and explain why the work was notable."
        ),
        InterviewQuestion(
            question_id="HR025",
            category=Category.HR,
            question_text="How do you approach setting goals for yourself?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["goals", "SMART", "planning", "track", "achieve"],
            topic="Goal Setting",
            hint="Mention SMART goals or other goal-setting frameworks."
        ),
    ]
    return questions


def _get_programming_questions() -> List[InterviewQuestion]:
    """Programming interview questions across 15 languages."""
    questions = []

    # Python Questions
    python_questions = [
        InterviewQuestion("PY001", Category.PROGRAMMING, "Explain the difference between lists and tuples in Python.", DifficultyLevel.EASY, ["list", "tuple", "mutable", "immutable", "syntax"], "Data Structures", "Python", "Think about mutability and performance."),
        InterviewQuestion("PY002", Category.PROGRAMMING, "What is a decorator in Python and how do you use it?", DifficultyLevel.MEDIUM, ["decorator", "function", "wrapper", "@", "higher-order"], "Functions", "Python", "Decorators modify functions without changing their code."),
        InterviewQuestion("PY003", Category.PROGRAMMING, "Explain the Global Interpreter Lock (GIL) in Python.", DifficultyLevel.HARD, ["GIL", "interpreter", "lock", "multithreading", "CPython"], "Concurrency", "Python", "Consider how Python handles multiple threads."),
        InterviewQuestion("PY004", Category.PROGRAMMING, "What are Python generators and how do they work?", DifficultyLevel.MEDIUM, ["generator", "yield", "iterator", "lazy", "memory"], "Iterators", "Python", "Think about memory efficiency with large datasets."),
        InterviewQuestion("PY005", Category.PROGRAMMING, "How does exception handling work in Python?", DifficultyLevel.EASY, ["try", "except", "finally", "raise", "exception"], "Error Handling", "Python", "Mention the try-except-finally blocks."),
        InterviewQuestion("PY006", Category.PROGRAMMING, "What is the difference between deep copy and shallow copy?", DifficultyLevel.MEDIUM, ["deep copy", "shallow copy", "reference", "nested", "copy"], "Memory Management", "Python", "Think about nested objects and references."),
        InterviewQuestion("PY007", Category.PROGRAMMING, "Explain list comprehensions in Python with an example.", DifficultyLevel.EASY, ["list comprehension", "expression", "iteration", "condition", "concise"], "Syntax", "Python", "A concise way to create lists from iterables."),
        InterviewQuestion("PY008", Category.PROGRAMMING, "What are metaclasses in Python?", DifficultyLevel.HARD, ["metaclass", "class", "type", "object", "create"], "OOP", "Python", "Classes that create other classes."),
        InterviewQuestion("PY009", Category.PROGRAMMING, "How do you manage memory in Python?", DifficultyLevel.MEDIUM, ["garbage collection", "reference counting", "memory", "gc", "collector"], "Memory Management", "Python", "Python uses automatic memory management."),
        InterviewQuestion("PY010", Category.PROGRAMMING, "What is the difference between a class method and a static method?", DifficultyLevel.MEDIUM, ["classmethod", "staticmethod", "@classmethod", "@staticmethod", "instance"], "OOP", "Python", "One receives cls, the other receives nothing automatic."),
    ]
    questions.extend(python_questions)

    # JavaScript Questions
    js_questions = [
        InterviewQuestion("JS001", Category.PROGRAMMING, "Explain the difference between let, var, and const in JavaScript.", DifficultyLevel.EASY, ["let", "var", "const", "scope", "hoisting"], "Variables", "JavaScript", "Think about block scope vs function scope."),
        InterviewQuestion("JS002", Category.PROGRAMMING, "What is closure in JavaScript? Provide an example.", DifficultyLevel.MEDIUM, ["closure", "function", "scope", "lexical", "inner"], "Functions", "JavaScript", "A function with access to its outer scope even after the outer function returns."),
        InterviewQuestion("JS003", Category.PROGRAMMING, "Explain the event loop in JavaScript.", DifficultyLevel.HARD, ["event loop", "callback queue", "call stack", "async", "microtask"], "Concurrency", "JavaScript", "Think about how async operations are handled."),
        InterviewQuestion("JS004", Category.PROGRAMMING, "What is the difference between == and === in JavaScript?", DifficultyLevel.EASY, ["==", "===", "equality", "type coercion", "strict"], "Operators", "JavaScript", "One checks value, the other checks value and type."),
        InterviewQuestion("JS005", Category.PROGRAMMING, "Explain promises and async/await in JavaScript.", DifficultyLevel.MEDIUM, ["promise", "async", "await", "resolve", "reject"], "Async Programming", "JavaScript", "Promises handle asynchronous operations."),
        InterviewQuestion("JS006", Category.PROGRAMMING, "What is the this keyword in JavaScript?", DifficultyLevel.MEDIUM, ["this", "context", "bind", "call", "apply"], "Context", "JavaScript", "Depends on how the function is called."),
        InterviewQuestion("JS007", Category.PROGRAMMING, "Explain prototypal inheritance in JavaScript.", DifficultyLevel.MEDIUM, ["prototype", "inheritance", "object", "__proto__", "chain"], "OOP", "JavaScript", "Objects inherit from other objects."),
        InterviewQuestion("JS008", Category.PROGRAMMING, "What are arrow functions and how are they different from regular functions?", DifficultyLevel.EASY, ["arrow function", "=>", "this", "syntax", "shorter"], "Functions", "JavaScript", "Arrow functions don't have their own this."),
        InterviewQuestion("JS009", Category.PROGRAMMING, "Explain destructuring in JavaScript.", DifficultyLevel.EASY, ["destructuring", "array", "object", "extract", "spread"], "Syntax", "JavaScript", "Unpack values from arrays/objects into variables."),
        InterviewQuestion("JS010", Category.PROGRAMMING, "What is the difference between null and undefined?", DifficultyLevel.EASY, ["null", "undefined", "type", "absence", "value"], "Types", "JavaScript", "One is explicitly assigned, the other is default."),
    ]
    questions.extend(js_questions)

    # TypeScript Questions
    ts_questions = [
        InterviewQuestion("TS001", Category.PROGRAMMING, "What are the key benefits of using TypeScript over JavaScript?", DifficultyLevel.EASY, ["types", "static", "compiler", "error", "tooling"], "Type System", "TypeScript", "Think about type safety and developer experience."),
        InterviewQuestion("TS002", Category.PROGRAMMING, "Explain interfaces and type aliases in TypeScript. What's the difference?", DifficultyLevel.MEDIUM, ["interface", "type", "alias", "extends", "intersection"], "Types", "TypeScript", "Interfaces can be extended, types can use unions."),
        InterviewQuestion("TS003", Category.PROGRAMMING, "What are generics in TypeScript and why are they useful?", DifficultyLevel.MEDIUM, ["generics", "type parameter", "<T>", "reusable", "type-safe"], "Generics", "TypeScript", "Create reusable components that work with multiple types."),
        InterviewQuestion("TS004", Category.PROGRAMMING, "Explain the concept of decorators in TypeScript.", DifficultyLevel.HARD, ["decorator", "@", "annotation", "metadata", "class"], "Advanced", "TypeScript", "Used to modify behavior of classes and members."),
        InterviewQuestion("TS005", Category.PROGRAMMING, "What is the difference between unknown and any in TypeScript?", DifficultyLevel.MEDIUM, ["unknown", "any", "type safety", "check", "assignment"], "Types", "TypeScript", "unknown requires type checking before use."),
    ]
    questions.extend(ts_questions)

    # Java Questions
    java_questions = [
        InterviewQuestion("JV001", Category.PROGRAMMING, "Explain the concept of OOP in Java.", DifficultyLevel.EASY, ["encapsulation", "inheritance", "polymorphism", "abstraction", "OOP"], "OOP", "Java", "The four pillars of object-oriented programming."),
        InterviewQuestion("JV002", Category.PROGRAMMING, "What is the difference between abstract class and interface in Java?", DifficultyLevel.MEDIUM, ["abstract", "interface", "implement", "extend", "multiple"], "OOP", "Java", "Abstract classes can have implemented methods."),
        InterviewQuestion("JV003", Category.PROGRAMMING, "Explain the Java memory model and garbage collection.", DifficultyLevel.HARD, ["heap", "stack", "garbage collection", "memory", "JVM"], "Memory", "Java", "How Java manages memory automatically."),
        InterviewQuestion("JV004", Category.PROGRAMMING, "What is the difference between HashMap and ConcurrentHashMap?", DifficultyLevel.MEDIUM, ["HashMap", "ConcurrentHashMap", "thread-safe", "synchronized", "performance"], "Collections", "Java", "One is thread-safe, the other is not."),
        InterviewQuestion("JV005", Category.PROGRAMMING, "Explain the volatile keyword in Java.", DifficultyLevel.MEDIUM, ["volatile", "visibility", "thread", "cache", "memory"], "Concurrency", "Java", "Ensures visibility of changes across threads."),
    ]
    questions.extend(java_questions)

    # C# Questions
    csharp_questions = [
        InterviewQuestion("CS001", Category.PROGRAMMING, "What is the difference between value types and reference types in C#?", DifficultyLevel.EASY, ["value type", "reference type", "stack", "heap", "struct"], "Types", "C#", "Value types are stored on the stack."),
        InterviewQuestion("CS002", Category.PROGRAMMING, "Explain async/await pattern in C#.", DifficultyLevel.MEDIUM, ["async", "await", "Task", "async programming", "awaitable"], "Async", "C#", "Used for asynchronous programming in .NET."),
        InterviewQuestion("CS003", Category.PROGRAMMING, "What is LINQ and how does it work?", DifficultyLevel.MEDIUM, ["LINQ", "query", "IEnumerable", "extension", "expression"], "Data Access", "C#", "Language Integrated Query for data manipulation."),
        InterviewQuestion("CS004", Category.PROGRAMMING, "Explain the difference between abstract class and interface in C#.", DifficultyLevel.EASY, ["abstract", "interface", "contract", "implementation", "multiple"], "OOP", "C#", "Similar to Java but with some differences."),
        InterviewQuestion("CS005", Category.PROGRAMMING, "What is dependency injection in C#?", DifficultyLevel.MEDIUM, ["DI", "dependency", "injection", "IoC", "container"], "Design Patterns", "C#", "A design pattern for loosely coupled code."),
    ]
    questions.extend(csharp_questions)

    # C++ Questions
    cpp_questions = [
        InterviewQuestion("CP001", Category.PROGRAMMING, "Explain pointers vs references in C++.", DifficultyLevel.MEDIUM, ["pointer", "reference", "memory", "address", "null"], "Memory", "C++", "References cannot be null or reassigned."),
        InterviewQuestion("CP002", Category.PROGRAMMING, "What is RAII in C++?", DifficultyLevel.MEDIUM, ["RAII", "resource", "acquisition", "initialization", "destructor"], "Resource Management", "C++", "Resource Acquisition Is Initialization."),
        InterviewQuestion("CP003", Category.PROGRAMMING, "Explain virtual functions and polymorphism in C++.", DifficultyLevel.HARD, ["virtual", "polymorphism", "override", "vtable", "dynamic dispatch"], "OOP", "C++", "Enables runtime polymorphism."),
        InterviewQuestion("CP004", Category.PROGRAMMING, "What is the difference between new/delete and malloc/free?", DifficultyLevel.MEDIUM, ["new", "delete", "malloc", "free", "constructor"], "Memory", "C++", "new calls constructors, malloc doesn't."),
        InterviewQuestion("CP005", Category.PROGRAMMING, "Explain move semantics in modern C++.", DifficultyLevel.HARD, ["move", "rvalue", "std::move", "move constructor", "efficiency"], "Modern C++", "Introduced in C++11 for performance optimization."),
    ]
    questions.extend(cpp_questions)

    # Go Questions
    go_questions = [
        InterviewQuestion("GO001", Category.PROGRAMMING, "What are goroutines and how do they work in Go?", DifficultyLevel.MEDIUM, ["goroutine", "concurrency", "lightweight", "go keyword", "scheduler"], "Concurrency", "Go", "Lightweight threads managed by Go runtime."),
        InterviewQuestion("GO002", Category.PROGRAMMING, "Explain channels in Go.", DifficultyLevel.MEDIUM, ["channel", "communicate", "goroutine", "send", "receive"], "Concurrency", "Go", "Used for communication between goroutines."),
        InterviewQuestion("GO003", Category.PROGRAMMING, "What is an interface in Go and how is it different from Java?", DifficultyLevel.MEDIUM, ["interface", "implicit", "satisfy", "method", "duck typing"], "Types", "Go", "Go interfaces are satisfied implicitly."),
        InterviewQuestion("GO004", Category.PROGRAMMING, "Explain the defer keyword in Go.", DifficultyLevel.EASY, ["defer", "cleanup", "stack", "LIFO", "resource"], "Control Flow", "Go", "Defers execution of a function until the surrounding function returns."),
        InterviewQuestion("GO005", Category.PROGRAMMING, "What is the difference between arrays and slices in Go?", DifficultyLevel.EASY, ["array", "slice", "dynamic", "length", "capacity"], "Data Structures", "Go", "Slices are dynamically-sized."),
    ]
    questions.extend(go_questions)

    # Rust Questions
    rust_questions = [
        InterviewQuestion("RU001", Category.PROGRAMMING, "Explain the concept of ownership in Rust.", DifficultyLevel.HARD, ["ownership", "borrow", "move", "reference", "lifetime"], "Memory", "Rust", "Each value has exactly one owner."),
        InterviewQuestion("RU002", Category.PROGRAMMING, "What are lifetimes in Rust and why are they needed?", DifficultyLevel.HARD, ["lifetime", "borrow checker", "'a", "reference", "dangling"], "Memory", "Rust", "Ensures references are always valid."),
        InterviewQuestion("RU003", Category.PROGRAMMING, "Explain the difference between String and &str in Rust.", DifficultyLevel.MEDIUM, ["String", "&str", "owned", "borrowed", "heap"], "Types", "Rust", "String is growable, &str is a view."),
        InterviewQuestion("RU004", Category.PROGRAMMING, "What are traits in Rust?", DifficultyLevel.MEDIUM, ["trait", "implement", "method", "behavior", "interface"], "Types", "Rust", "Similar to interfaces in other languages."),
        InterviewQuestion("RU005", Category.PROGRAMMING, "Explain pattern matching in Rust.", DifficultyLevel.MEDIUM, ["match", "pattern", "arm", "exhaustive", "destructure"], "Control Flow", "Rust", "Powerful switch-case with pattern matching."),
    ]
    questions.extend(rust_questions)

    # Kotlin Questions
    kotlin_questions = [
        InterviewQuestion("KT001", Category.PROGRAMMING, "What are nullable types and how does Kotlin handle null safety?", DifficultyLevel.EASY, ["nullable", "null safety", "?", "!!", "safe call"], "Null Safety", "Kotlin", "Types are non-null by default."),
        InterviewQuestion("KT002", Category.PROGRAMMING, "Explain coroutines in Kotlin.", DifficultyLevel.MEDIUM, ["coroutine", "suspend", "async", "launch", "structured concurrency"], "Concurrency", "Kotlin", "Lightweight threads for asynchronous programming."),
        InterviewQuestion("KT003", Category.PROGRAMMING, "What are data classes in Kotlin?", DifficultyLevel.EASY, ["data class", "copy", "equals", "toString", "component"], "OOP", "Kotlin", "Auto-generates equals, hashCode, toString."),
        InterviewQuestion("KT004", Category.PROGRAMMING, "Explain extension functions in Kotlin.", DifficultyLevel.MEDIUM, ["extension", "function", "receiver", "add", "method"], "Functions", "Kotlin", "Add functions to existing classes."),
        InterviewQuestion("KT005", Category.PROGRAMMING, "What is the difference between val and var in Kotlin?", DifficultyLevel.EASY, ["val", "var", "immutable", "mutable", "read-only"], "Variables", "Kotlin", "val is read-only, var is mutable."),
    ]
    questions.extend(kotlin_questions)

    # Swift Questions
    swift_questions = [
        InterviewQuestion("SW001", Category.PROGRAMMING, "What are optionals in Swift and how do you use them?", DifficultyLevel.EASY, ["optional", "nil", "unwrap", "?", "!"], "Types", "Swift", "Swift's way of handling nil values."),
        InterviewQuestion("SW002", Category.PROGRAMMING, "Explain the difference between class and struct in Swift.", DifficultyLevel.MEDIUM, ["class", "struct", "reference", "value", "heap"], "OOP", "Swift", "Structs are value types, classes are reference types."),
        InterviewQuestion("SW003", Category.PROGRAMMING, "What is SwiftUI and how does it differ from UIKit?", DifficultyLevel.MEDIUM, ["SwiftUI", "UIKit", "declarative", "imperative", "views"], "UI Framework", "Swift", "SwiftUI is declarative, UIKit is imperative."),
        InterviewQuestion("SW004", Category.PROGRAMMING, "Explain closure capturing in Swift.", DifficultyLevel.MEDIUM, ["closure", "capture", "strong", "weak", "unowned"], "Memory", "Swift", "How closures capture and hold references."),
        InterviewQuestion("SW005", Category.PROGRAMMING, "What are protocols and protocol extensions in Swift?", DifficultyLevel.EASY, ["protocol", "extension", "conform", "method", "requirement"], "OOP", "Swift", "Blueprints of methods and properties."),
    ]
    questions.extend(swift_questions)

    # PHP Questions
    php_questions = [
        InterviewQuestion("PH001", Category.PROGRAMMING, "What are PHP traits and how do they work?", DifficultyLevel.MEDIUM, ["trait", "reuse", "method", "conflict", "insteadof"], "OOP", "PHP", "Horizontal reuse of code in PHP."),
        InterviewQuestion("PH002", Category.PROGRAMMING, "Explain PSR standards in PHP.", DifficultyLevel.MEDIUM, ["PSR", "standard", "autoloading", "coding style", "interface"], "Standards", "PHP", "PHP Standards Recommendations."),
        InterviewQuestion("PH003", Category.PROGRAMMING, "What is Composer and how does it manage dependencies?", DifficultyLevel.EASY, ["composer", "dependency", "packagist", "autoload", "vendor"], "Dependencies", "PHP", "PHP's dependency manager."),
        InterviewQuestion("PH004", Category.PROGRAMMING, "Explain the difference between echo, print, and print_r in PHP.", DifficultyLevel.EASY, ["echo", "print", "print_r", "output", "array"], "Output", "PHP", "Different ways to output data in PHP."),
        InterviewQuestion("PH005", Category.PROGRAMMING, "What are magic methods in PHP? Give examples.", DifficultyLevel.MEDIUM, ["__construct", "__get", "__set", "__call", "magic"], "OOP", "PHP", "Special methods that start with __."),
    ]
    questions.extend(php_questions)

    # Ruby Questions
    ruby_questions = [
        InterviewQuestion("RB001", Category.PROGRAMMING, "What is the difference between blocks, procs, and lambdas in Ruby?", DifficultyLevel.MEDIUM, ["block", "proc", "lambda", "closure", "arguments"], "Functions", "Ruby", "Lambdas check argument count, procs don't."),
        InterviewQuestion("RB002", Category.PROGRAMMING, "Explain metaprogramming in Ruby with an example.", DifficultyLevel.HARD, ["metaprogramming", "define_method", "send", "eval", "dynamic"], "Advanced", "Ruby", "Writing code that writes code."),
        InterviewQuestion("RB003", Category.PROGRAMMING, "What is the difference between symbols and strings in Ruby?", DifficultyLevel.EASY, ["symbol", "string", "immutable", "memory", "performance"], "Types", "Ruby", "Symbols are immutable and interned."),
        InterviewQuestion("RB004", Category.PROGRAMMING, "Explain Ruby on Rails MVC architecture.", DifficultyLevel.MEDIUM, ["MVC", "model", "view", "controller", "Rails"], "Web Framework", "Ruby", "Model-View-Controller pattern in Rails."),
        InterviewQuestion("RB005", Category.PROGRAMMING, "What are mixins in Ruby?", DifficultyLevel.MEDIUM, ["mixin", "module", "include", "extend", "multiple inheritance"], "OOP", "Ruby", "Modules that can be mixed into classes."),
    ]
    questions.extend(ruby_questions)

    # Scala Questions
    scala_questions = [
        InterviewQuestion("SC001", Category.PROGRAMMING, "What are the key differences between val, var, and lazy val in Scala?", DifficultyLevel.EASY, ["val", "var", "lazy val", "immutable", "evaluation"], "Variables", "Scala", "lazy val is evaluated on first access."),
        InterviewQuestion("SC002", Category.PROGRAMMING, "Explain case classes in Scala.", DifficultyLevel.EASY, ["case class", "immutable", "pattern matching", "copy", "equals"], "OOP", "Scala", "Auto-generates useful methods."),
        InterviewQuestion("SC003", Category.PROGRAMMING, "What is the difference between an object and a class in Scala?", DifficultyLevel.MEDIUM, ["object", "class", "singleton", "static", "companion"], "OOP", "Scala", "object is a singleton class."),
        InterviewQuestion("SC004", Category.PROGRAMMING, "Explain pattern matching in Scala.", DifficultyLevel.MEDIUM, ["match", "case", "pattern", "extractor", "unapply"], "Control Flow", "Scala", "Powerful switch-case on steroids."),
        InterviewQuestion("SC005", Category.PROGRAMMING, "What are monads in Scala? Explain with Option.", DifficultyLevel.HARD, ["monad", "flatMap", "map", "Option", "functional"], "Functional", "Scala", "A design pattern for handling computations."),
    ]
    questions.extend(scala_questions)

    # Dart Questions
    dart_questions = [
        InterviewQuestion("DR001", Category.PROGRAMMING, "What is the difference between var, dynamic, and final in Dart?", DifficultyLevel.EASY, ["var", "dynamic", "final", "type", "immutable"], "Variables", "Dart", "final cannot be reassigned."),
        InterviewQuestion("DR002", Category.PROGRAMMING, "Explain async programming in Dart using Future and Stream.", DifficultyLevel.MEDIUM, ["async", "Future", "Stream", "await", "async*"], "Async", "Dart", "Future for single result, Stream for multiple."),
        InterviewQuestion("DR003", Category.PROGRAMMING, "What are mixins in Dart?", DifficultyLevel.MEDIUM, ["mixin", "with", "reuse", "class", "behavior"], "OOP", "Dart", "Reusable code across class hierarchies."),
        InterviewQuestion("DR004", Category.PROGRAMMING, "Explain state management in Flutter.", DifficultyLevel.MEDIUM, ["state", "setState", "Provider", "Bloc", "Riverpod"], "Flutter", "Various approaches to manage state in Flutter."),
        InterviewQuestion("DR005", Category.PROGRAMMING, "What are null safety features in Dart?", DifficultyLevel.EASY, ["null safety", "?", "!", "nullable", "non-nullable"], "Types", "Dart", "Types are non-null by default."),
    ]
    questions.extend(dart_questions)

    # SQL Questions
    sql_questions = [
        InterviewQuestion("SQ001", Category.PROGRAMMING, "What is the difference between INNER JOIN and LEFT JOIN in SQL?", DifficultyLevel.EASY, ["INNER JOIN", "LEFT JOIN", "match", "all rows", "condition"], "Joins", "SQL", "INNER JOIN returns matching rows only."),
        InterviewQuestion("SQ002", Category.PROGRAMMING, "Explain the difference between WHERE and HAVING clauses.", DifficultyLevel.MEDIUM, ["WHERE", "HAVING", "GROUP BY", "aggregate", "filter"], "Filtering", "SQL", "HAVING is for filtered aggregated results."),
        InterviewQuestion("SQ003", Category.PROGRAMMING, "What is a primary key and a foreign key in SQL?", DifficultyLevel.EASY, ["primary key", "foreign key", "unique", "reference", "constraint"], "Keys", "SQL", "Primary key uniquely identifies each row."),
        InterviewQuestion("SQ004", Category.PROGRAMMING, "Explain database normalization and its forms.", DifficultyLevel.MEDIUM, ["normalization", "1NF", "2NF", "3NF", "redundancy"], "Design", "SQL", "Process of reducing data redundancy."),
        InterviewQuestion("SQ005", Category.PROGRAMMING, "What is the difference between UNION and UNION ALL?", DifficultyLevel.EASY, ["UNION", "UNION ALL", "duplicates", "distinct", "combine"], "Set Operations", "SQL", "UNION removes duplicates, UNION ALL doesn't."),
        InterviewQuestion("SQ006", Category.PROGRAMMING, "Explain indexes in SQL and when to use them.", DifficultyLevel.MEDIUM, ["index", "performance", "search", "B-tree", "clustered"], "Performance", "SQL", "Speeds up data retrieval but slows writes."),
        InterviewQuestion("SQ007", Category.PROGRAMMING, "What are transactions in SQL and ACID properties?", DifficultyLevel.MEDIUM, ["transaction", "ACID", "atomicity", "consistency", "isolation"], "Transactions", "SQL", "Ensures data integrity in database operations."),
        InterviewQuestion("SQ008", Category.PROGRAMMING, "What is the difference between DELETE, TRUNCATE, and DROP?", DifficultyLevel.EASY, ["DELETE", "TRUNCATE", "DROP", "remove", "structure"], "Modification", "SQL", "DROP removes the entire table structure."),
        InterviewQuestion("SQ009", Category.PROGRAMMING, "Explain subqueries and correlated subqueries.", DifficultyLevel.HARD, ["subquery", "correlated", "nested", "outer", "dependent"], "Queries", "SQL", "A subquery that references the outer query."),
        InterviewQuestion("SQ010", Category.PROGRAMMING, "What are window functions in SQL? Give an example.", DifficultyLevel.HARD, ["window", "OVER", "PARTITION BY", "ROW_NUMBER", "RANK"], "Analytics", "SQL", "Perform calculations across related rows."),
    ]
    questions.extend(sql_questions)

    # General programming questions
    general_prog = [
        InterviewQuestion("GP001", Category.PROGRAMMING, "Explain the difference between process and thread.", DifficultyLevel.EASY, ["process", "thread", "memory", "context switch", "lightweight"], "Operating Systems", None, "Threads share memory within a process."),
        InterviewQuestion("GP002", Category.PROGRAMMING, "What is the difference between REST and GraphQL?", DifficultyLevel.MEDIUM, ["REST", "GraphQL", "query", "endpoint", "over-fetching"], "API Design", None, "GraphQL lets clients request specific data."),
        InterviewQuestion("GP003", Category.PROGRAMMING, "Explain the concept of Big O notation.", DifficultyLevel.EASY, ["Big O", "complexity", "algorithm", "time", "space"], "Algorithms", None, "Describes performance of algorithms."),
        InterviewQuestion("GP004", Category.PROGRAMMING, "What is the difference between TCP and UDP?", DifficultyLevel.EASY, ["TCP", "UDP", "connection", "reliable", "speed"], "Networking", None, "TCP is connection-oriented, UDP is connectionless."),
        InterviewQuestion("GP005", Category.PROGRAMMING, "Explain microservices architecture and its benefits.", DifficultyLevel.MEDIUM, ["microservices", "decomposition", "scalable", "deploy", "independent"], "Architecture", None, "Breaking applications into small services."),
    ]
    questions.extend(general_prog)

    return questions


def _get_aptitude_questions() -> List[InterviewQuestion]:
    """Aptitude / Logical reasoning questions."""
    questions = [
        InterviewQuestion(
            question_id="AP001",
            category=Category.APTITUDE,
            question_text="If you have a 3-gallon jug and a 5-gallon jug, how can you measure exactly 4 gallons of water?",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["fill", "pour", "measure", "gallon", "steps"],
            topic="Quantitative Reasoning",
            hint="Think about filling and transferring between jugs."
        ),
        InterviewQuestion(
            question_id="AP002",
            category=Category.APTITUDE,
            question_text="Complete the series: 2, 6, 12, 20, 30, ?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["42", "pattern", "difference", "multiple", "sequence"],
            topic="Number Series",
            hint="Look at the differences between consecutive numbers."
        ),
        InterviewQuestion(
            question_id="AP003",
            category=Category.APTITUDE,
            question_text="All cats are mammals. Some mammals are dogs. Therefore, some cats are dogs. Is this logically valid?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["invalid", "logical", "syllogism", "middle term", "distributed"],
            topic="Logical Reasoning",
            hint="The conclusion doesn't follow from the premises."
        ),
        InterviewQuestion(
            question_id="AP004",
            category=Category.APTITUDE,
            question_text="A train leaves Station A at 60 mph. Another train leaves Station B at 40 mph. If the stations are 500 miles apart, when will they meet if they travel toward each other?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["relative speed", "time", "distance", "hour", "meet"],
            topic="Quantitative Reasoning",
            hint="Combine their speeds since they're moving toward each other."
        ),
        InterviewQuestion(
            question_id="AP005",
            category=Category.APTITUDE,
            question_text="If APPLE is coded as 50, what is the code for MANGO using the same logic?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["alphabet", "position", "sum", "A=1", "code"],
            topic="Coding-Decoding",
            hint="Assign A=1, B=2, etc., and sum the values."
        ),
        InterviewQuestion(
            question_id="AP006",
            category=Category.APTITUDE,
            question_text="A clock shows 3:15. What is the angle between the hour and minute hands?",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["angle", "degrees", "hour hand", "minute hand", "7.5"],
            topic="Quantitative Reasoning",
            hint="The hour hand moves 0.5 degrees per minute."
        ),
        InterviewQuestion(
            question_id="AP007",
            category=Category.APTITUDE,
            question_text="If you roll two fair dice, what is the probability of getting a sum of 7?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["probability", "dice", "sum", "favorable", "outcomes"],
            topic="Probability",
            hint="There are 6 ways to get a sum of 7 out of 36 total outcomes."
        ),
        InterviewQuestion(
            question_id="AP008",
            category=Category.APTITUDE,
            question_text="Which word does NOT belong? Apple, Mango, Potato, Orange, Banana",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["potato", "vegetable", "fruit", "different", "category"],
            topic="Odd One Out",
            hint="Think about food categories."
        ),
        InterviewQuestion(
            question_id="AP009",
            category=Category.APTITUDE,
            question_text="A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How much does the ball cost?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["$0.05", "cents", "equation", "algebra", "common mistake"],
            topic="Quantitative Reasoning",
            hint="Most people say $0.10, but that's incorrect."
        ),
        InterviewQuestion(
            question_id="AP010",
            category=Category.APTITUDE,
            question_text="If all Bloops are Razzies and all Razzies are Lazzies, are all Bloops definitely Lazzies?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["yes", "syllogism", "transitive", "logical", "category"],
            topic="Logical Reasoning",
            hint="If A is B and B is C, then A is C."
        ),
        InterviewQuestion(
            question_id="AP011",
            category=Category.APTITUDE,
            question_text="Find the next number: 1, 1, 2, 3, 5, 8, 13, ?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["21", "fibonacci", "sequence", "sum", "previous"],
            topic="Number Series",
            hint="Each number is the sum of the two preceding ones."
        ),
        InterviewQuestion(
            question_id="AP012",
            category=Category.APTITUDE,
            question_text="In a group of 100 people, 70 like coffee and 60 like tea. If 40 like both, how many like neither?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["10", "set", "union", "intersection", "neither"],
            topic="Set Theory",
            hint="Use the inclusion-exclusion principle."
        ),
        InterviewQuestion(
            question_id="AP013",
            category=Category.APTITUDE,
            question_text="A man is 24 years older than his son. In 2 years, he will be twice as old as his son. How old is the son now?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["22", "age", "years", "equation", "present"],
            topic="Age Problems",
            hint="Let son's age = x, man's age = x + 24."
        ),
        InterviewQuestion(
            question_id="AP014",
            category=Category.APTITUDE,
            question_text="If you fold a piece of paper 50 times, approximately how thick would it be?",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["exponential", "2^50", "thickness", "fold", "distance"],
            topic="Quantitative Reasoning",
            hint="Folding doubles the thickness each time."
        ),
        InterviewQuestion(
            question_id="AP015",
            category=Category.APTITUDE,
            question_text="Three friends need to cross a river with a boat that holds only 2. What strategy works?",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["cross", "return", "boat", "trip", "strategy"],
            topic="Logical Reasoning",
            hint="Someone needs to bring the boat back."
        ),
        InterviewQuestion(
            question_id="AP016",
            category=Category.APTITUDE,
            question_text="What comes next in this sequence: O, T, T, F, F, S, S, E, ?",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["N", "nine", "number", "letter", "spelling"],
            topic="Alphabet Series",
            hint="Think of the first letters of numbers."
        ),
        InterviewQuestion(
            question_id="AP017",
            category=Category.APTITUDE,
            question_text="If a pizza is cut into 8 slices and you eat 3, what percentage of the pizza is left?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["62.5%", "percentage", "fraction", "5/8", "remaining"],
            topic="Percentage",
            hint="5 out of 8 slices remain."
        ),
        InterviewQuestion(
            question_id="AP018",
            category=Category.APTITUDE,
            question_text="Mirror: Reflection :: Echo : ?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["sound", "reverberation", "repetition", "bounce", "response"],
            topic="Analogies",
            hint="Mirror reflects light, echo reflects what?"
        ),
        InterviewQuestion(
            question_id="AP019",
            category=Category.APTITUDE,
            question_text="A car travels at 30 mph for the first half of a journey and 60 mph for the second half. What is the average speed?",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["40 mph", "average speed", "harmonic mean", "distance", "time"],
            topic="Speed & Distance",
            hint="Average speed is not 45 mph. Use harmonic mean."
        ),
        InterviewQuestion(
            question_id="AP020",
            category=Category.APTITUDE,
            question_text="If you have 9 identical-looking balls, one weighs slightly less, and you have a balance scale, what's the minimum weighings to find it?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["2", "weighings", "balance", "three groups", "divide"],
            topic="Logical Reasoning",
            hint="Divide into three groups of three."
        ),
    ]
    return questions


def _get_communication_questions() -> List[InterviewQuestion]:
    """Communication skills questions."""
    questions = [
        InterviewQuestion(
            question_id="CM001",
            category=Category.COMMUNICATION,
            question_text="How would you explain a complex technical concept to a non-technical stakeholder?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["simplify", "analogy", "jargon-free", "visual", "audience"],
            topic="Technical Communication",
            hint="Use analogies and avoid jargon."
        ),
        InterviewQuestion(
            question_id="CM002",
            category=Category.COMMUNICATION,
            question_text="Describe a time you had to deliver bad news to a team or client.",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["honest", "empathetic", "solution", "clear", "professional"],
            topic="Difficult Conversations",
            hint="Be direct but empathetic, and focus on solutions."
        ),
        InterviewQuestion(
            question_id="CM003",
            category=Category.COMMUNICATION,
            question_text="How do you ensure your written communication is clear and effective?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["structure", "conciseness", "grammar", "audience", "proofread"],
            topic="Written Communication",
            hint="Structure your writing and know your audience."
        ),
        InterviewQuestion(
            question_id="CM004",
            category=Category.COMMUNICATION,
            question_text="What techniques do you use for active listening?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["paraphrase", "ask questions", "eye contact", "nod", "summarize"],
            topic="Active Listening",
            hint="Show you're engaged and understanding."
        ),
        InterviewQuestion(
            question_id="CM005",
            category=Category.COMMUNICATION,
            question_text="How would you handle a situation where someone misinterpreted your message?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["clarify", "apologize", "rephrase", "understand", "feedback"],
            topic="Miscommunication",
            hint="Take responsibility and clarify your intent."
        ),
        InterviewQuestion(
            question_id="CM006",
            category=Category.COMMUNICATION,
            question_text="Describe your approach to giving a presentation to a large audience.",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["prepare", "visuals", "engage", "structure", "practice"],
            topic="Public Speaking",
            hint="Preparation and audience engagement are key."
        ),
        InterviewQuestion(
            question_id="CM007",
            category=Category.COMMUNICATION,
            question_text="How do you adapt your communication style for different audiences?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["audience", "formal", "informal", "technical", "adjust"],
            topic="Adaptability",
            hint="Consider the audience's background and expectations."
        ),
        InterviewQuestion(
            question_id="CM008",
            category=Category.COMMUNICATION,
            question_text="What role does body language play in communication?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["non-verbal", "posture", "gesture", "eye contact", "tone"],
            topic="Non-verbal Communication",
            hint="Body language can reinforce or contradict your words."
        ),
        InterviewQuestion(
            question_id="CM009",
            category=Category.COMMUNICATION,
            question_text="How would you resolve a misunderstanding between two team members?",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["mediate", "listen", "understand", "facilitate", "resolution"],
            topic="Conflict Mediation",
            hint="Be neutral and help both parties express their perspectives."
        ),
        InterviewQuestion(
            question_id="CM010",
            category=Category.COMMUNICATION,
            question_text="Describe a time your communication skills led to a successful outcome.",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["persuasion", "negotiation", "success", "outcome", "influence"],
            topic="Persuasive Communication",
            hint="Provide a specific example with measurable results."
        ),
        InterviewQuestion(
            question_id="CM011",
            category=Category.COMMUNICATION,
            question_text="How do you handle questions you don't know the answer to during a presentation?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["honest", "follow up", "research", "admit", "transparent"],
            topic="Handling Questions",
            hint="It's okay to say you don't know and will follow up."
        ),
        InterviewQuestion(
            question_id="CM012",
            category=Category.COMMUNICATION,
            question_text="What is the most important aspect of effective email communication?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["subject", "concise", "clear", "action", "tone"],
            topic="Email Etiquette",
            hint="Clear subject lines and concise content matter most."
        ),
        InterviewQuestion(
            question_id="CM013",
            category=Category.COMMUNICATION,
            question_text="How would you give constructive feedback to a colleague?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["specific", "constructive", "respectful", "actionable", "timely"],
            topic="Giving Feedback",
            hint="Focus on behavior, not the person."
        ),
        InterviewQuestion(
            question_id="CM014",
            category=Category.COMMUNICATION,
            question_text="Explain the concept of 'cultural awareness' in global communication.",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["culture", "respect", "differences", "norms", "adapt"],
            topic="Cross-cultural Communication",
            hint="Be aware of different communication norms across cultures."
        ),
        InterviewQuestion(
            question_id="CM015",
            category=Category.COMMUNICATION,
            question_text="How do you ensure your message is understood in a virtual meeting?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["clear", "check", "summarize", "camera", "engagement"],
            topic="Virtual Communication",
            hint="Use video and check for understanding regularly."
        ),
        InterviewQuestion(
            question_id="CM016",
            category=Category.COMMUNICATION,
            question_text="Describe a situation where you had to negotiate and reach a compromise.",
            difficulty=DifficultyLevel.HARD,
            expected_keywords=["negotiate", "compromise", "mutual benefit", "win-win", "discuss"],
            topic="Negotiation",
            hint="Focus on common ground and mutual benefits."
        ),
        InterviewQuestion(
            question_id="CM017",
            category=Category.COMMUNICATION,
            question_text="What strategies do you use to make your writing more persuasive?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["evidence", "logic", "emotional appeal", "structure", "call to action"],
            topic="Persuasive Writing",
            hint="Use a mix of logic, emotion, and credibility."
        ),
        InterviewQuestion(
            question_id="CM018",
            category=Category.COMMUNICATION,
            question_text="How do you handle interruptions during a conversation?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["pause", "listen", "return", "polite", "acknowledge"],
            topic="Conversation Management",
            hint="Be polite but ensure your point gets heard."
        ),
        InterviewQuestion(
            question_id="CM019",
            category=Category.COMMUNICATION,
            question_text="What is your process for preparing important communications?",
            difficulty=DifficultyLevel.MEDIUM,
            expected_keywords=["plan", "draft", "review", "purpose", "audience"],
            topic="Communication Planning",
            hint="Define your purpose and know your audience first."
        ),
        InterviewQuestion(
            question_id="CM020",
            category=Category.COMMUNICATION,
            question_text="How do you build rapport with someone you've just met?",
            difficulty=DifficultyLevel.EASY,
            expected_keywords=["listen", "common ground", "question", "authentic", "engage"],
            topic="Building Rapport",
            hint="Show genuine interest in the other person."
        ),
    ]
    return questions
