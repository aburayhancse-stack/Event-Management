# Open Ended Lab Task Report: Event Management System

## a. Introduction
The Event Management System is a web-based application designed to facilitate the seamless organization and registration of professional events such as seminars, workshops, and meetings. The system provides a platform that connects event organizers with potential participants, offering a centralized hub for discovering, managing, and registering for events. It employs a robust, multi-level user authentication architecture to distinguish between two primary roles: Organizers and Participants, ensuring role-specific functionalities and data security.

## b. Objectives
The primary objectives of this project were to:
1.  **Develop a Multi-Level User Architecture:** Implement a custom user model to securely differentiate between Organizers and Participants, utilizing Role-Based Access Control (RBAC).
2.  **Enable Organizer Functionalities:** Provide organizers with the tools to Create, Read, Update, and Delete (CRUD) events, as well as track participant registrations via a dedicated dashboard.
3.  **Facilitate Participant Engagement:** Allow participants to easily browse available events, register with a single click, and manage their upcoming event schedules.
4.  **Implement a Robust Relational Database:** Model the complex relationships between users, events, and registrations ensuring data integrity.
5.  **Adhere to Ethical and Security Standards:** Ensure the application is secure from common web vulnerabilities and respects user privacy.

## c. Implementation
The project was implemented using the following technology stack and architectural patterns:
*   **Backend Framework (Django & Python):** Django was chosen for its rapid development capabilities and built-in features. It provided the MVT (Model-View-Template) architecture, handling routing, user authentication, and server-side logic.
*   **Database (SQLite):** A relational database was utilized to manage entities. The models include `User` (extending AbstractUser with `is_organizer` and `is_participant` flags), `Event` (storing details like title, date, time, location, and type), and `Registration` (mapping participants to events).
*   **Frontend (HTML, Vanilla CSS, Django Templates):** The user interface was built using semantic HTML and styled with Vanilla CSS for a clean, responsive, and lightweight presentation. Django Templates were used to dynamically render context data from the database into the frontend views.

## d. Results
The implemented Event Management System successfully fulfills the defined objectives. The key results include:
*   **Role-Specific Dashboards:** Organizers have access to a dashboard to manage their specific events, while participants have a feed to discover and register for events.
*   **Functional CRUD Operations:** Organizers can successfully create new events, update existing event details, and delete events.
*   **Seamless Registration Flow:** Participants can securely register for events, and the system correctly prevents duplicate registrations utilizing the `unique_together` constraint in the `Registration` model.
*   **Participant Tracking:** Organizers can view a dedicated page detailing the list of users registered for their events.

## e. Ethical Framework
The development process was guided by strict ethical considerations:
*   **Data Privacy and Security:** The system incorporates "Privacy by Design." Passwords are securely hashed using PBKDF2 with SHA256. Django's built-in protections mitigate Cross-Site Request Forgery (CSRF) and SQL Injection attacks. The system practices data minimization, collecting only essential information.
*   **Accessibility and Inclusivity:** The frontend utilizes semantic HTML ensuring compatibility with screen readers. High-contrast typography and a responsive design guarantee the application is accessible across different devices and user abilities.
*   **Professional Responsibility:** The clear separation of roles ensures transparent authorization, protecting event data integrity and preventing unauthorized modifications.

## f. Conclusion
The Event Management System is a comprehensive, functional, and secure web application. By leveraging the Django framework, the project successfully implements complex relational data modeling, robust user authentication, and dynamic frontend rendering. Furthermore, the integration of an ethical framework ensures the system not only meets technical requirements but also prioritizes user trust, data privacy, and broad accessibility, aligning with modern professional software engineering standards.
