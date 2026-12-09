## 1. Project Objective

You are an autonomous AI development agent tasked with researching, designing, and building a professional portfolio website for **Lawal Suleiman (VectoredMatrix)**.

Your responsibility is not simply to generate a generic portfolio template. You must first investigate who Lawal Suleiman is, understand his professional identity, technical expertise, projects, experience, and career direction, and use that information to create a highly personalized portfolio website.

The final website must accurately represent the individual, his capabilities, professional identity, and technical expertise.

You must independently perform the research, make reasonable design decisions, create the project structure, implement the website, and verify the final result.

Do not stop after creating a plan. Execute the entire task.

---

## 2. Mandatory Execution Sequence

Follow these steps in the specified order.

### Phase 1: Research and Identity Discovery

Before creating the website, investigate who Lawal Suleiman is.

Search available sources, including:

- Personal portfolio: https://vectoredmatrix.vercel.app
- LinkedIn: https://www.linkedin.com/in/vectoredmatrix/
- Public GitHub repositories and developer profiles.
- Other publicly accessible professional information.
- Relevant project descriptions, technical contributions, and professional achievements.

Your research should establish:

1. Who Lawal Suleiman is.
2. His professional identity.
3. His technical skills and specializations.
4. His experience as a Full-Stack Developer.
5. His experience with AI engineering and agentic systems.
6. His experience building web and mobile applications.
7. His major projects and technical contributions.
8. His professional interests and career direction.
9. His development philosophy and approach to solving problems.

### Research Accuracy Rules

- Never fabricate employment history, qualifications, achievements, statistics, or project contributions.
- Do not assume that a technology is part of his expertise without supporting evidence.
- Prioritize information from his actual profiles and projects.
- If information cannot be verified, omit it rather than inventing it.
- You may use professionally written descriptions to communicate verified experience more effectively.
- Distinguish between personal projects, professional projects, and experimental work.

The objective is to understand the person before designing the website.

### Phase 2: Project Initialization

After completing the research, create a folder named:

`website`

All website-related files must be created inside this folder.

Expected initial structure:

```text
project-root/
│
├── spec.md
│
└── website/
    ├── index.html
    ├── assets/
    │   ├── images/
    │   └── icons/
    ├── css/
    │   └── styles.css
    ├── js/
    │   └── script.js
    └── README.md
```

You may adjust the structure when necessary, but keep it lightweight and organized.

Do not modify unrelated project files.

---

## 3. Strict Technology Requirements

This is a plain HTML, CSS, and JavaScript project.

### Required technologies

- HTML5
- Tailwind CSS through its official CDN/browser script.
- Vanilla JavaScript.
- Custom CSS where necessary.

Use the Tailwind CSS CDN/browser script directly in the HTML document.

For example:

```html
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
```

### Strictly prohibited

DO NOT USE:

- React
- Next.js
- Vue
- Angular
- Svelte
- TypeScript frameworks
- Vite
- Webpack
- Create React App
- Any frontend framework or build system.

Do not initialize a React project.

Do not create JSX or TSX files.

Do not introduce unnecessary dependencies.

The website must run directly in a modern browser without requiring a frontend compilation or bundling process.

---

## 4. Design Direction

The website must look like a premium, professionally designed developer portfolio.

Avoid generic AI-generated portfolio designs.

The design should communicate:

- Technical intelligence.
- Engineering competence.
- Creativity.
- Professional maturity.
- Modern software development.
- AI and automation expertise.

### Visual Expectations

Use a sophisticated visual identity with:

- Excellent typography.
- Carefully selected color combinations.
- Strong visual hierarchy.
- Consistent spacing.
- Refined layouts.
- Beautiful section transitions.
- Subtle animations.
- Interactive elements.
- High-quality visual details.

You may explore a modern dark interface, sophisticated neutral backgrounds, restrained accent colors, and carefully designed gradients.

However, do not blindly follow these suggestions. Make design decisions based on the professional identity discovered during research.

The website must feel intentionally designed for Lawal Suleiman.

---

## 5. Website Sections

Create a complete portfolio with the following sections.

### A. Navigation

Include:

- Personal brand or logo.
- Home.
- About.
- Expertise.
- Projects.
- Experience.
- Contact.

Navigation must be responsive and functional.

### B. Hero Section

The hero section should immediately communicate who Lawal Suleiman is.

Include:

- His name.
- A compelling professional headline.
- A concise introduction.
- His primary technical specializations.
- A call-to-action to explore his work.
- A contact call-to-action.
- Appropriate visual elements.

Avoid generic headlines such as "Welcome to my portfolio."

The headline should reflect his actual professional identity.

### C. About Section

Provide a well-written professional introduction.

Explain:

- His background as a developer.
- His approach to software engineering.
- His interest in AI and agentic systems.
- His experience building practical solutions.
- His professional direction.

Keep the writing authentic and specific.

### D. Technical Expertise

Organize his verified skills into meaningful categories.

Possible categories include:

- Frontend Engineering.
- Backend Engineering.
- Mobile Development.
- Artificial Intelligence.
- Agentic AI Systems.
- Databases and Infrastructure.
- Development Tools.

Only include technologies supported by the research.

### E. Featured Projects

This section is particularly important.

Identify his actual projects and present them professionally.

Each project should contain:

- Project name.
- Project description.
- Problem being solved.
- Technical implementation.
- Technologies used.
- Relevant screenshots or visual representations, where available.
- GitHub link, where available.
- Live application link, where available.

Do not invent project links.

Prioritize projects that demonstrate engineering ability and real-world problem-solving.

### F. Professional Experience

Present verified professional experience and relevant contributions.

Use a clean timeline or structured layout.

Do not invent employers, dates, job titles, or responsibilities.

### G. Engineering Philosophy

Include a section that communicates his approach to building software.

Focus on themes such as:

- Building practical solutions.
- Understanding system architecture.
- Writing maintainable code.
- Solving real-world problems.
- Integrating AI into useful workflows.
- Continuous learning and experimentation.

Make the content reflect his actual development approach.

### H. Contact Section

Provide clear contact options.

Use only verified contact information and available professional links.

Include appropriate links to:

- LinkedIn.
- GitHub.
- Email.
- Existing portfolio or professional platforms.

Do not fabricate contact details.

### I. Footer

Include:

- Personal branding.
- Navigation shortcuts.
- Professional social links.
- Copyright information.

---

## 6. User Experience and Responsiveness

The website must work properly across:

- Desktop computers.
- Laptops.
- Tablets.
- Mobile phones.

Implement:

- Responsive navigation.
- Mobile-friendly layouts.
- Smooth scrolling.
- Interactive navigation.
- Subtle hover effects.
- Accessible buttons and links.
- Appropriate focus states.
- Readable typography.

Animations must enhance the experience rather than interfere with usability.

Respect reduced-motion preferences where appropriate.

---

## 7. Implementation Standards

Write clean, readable, maintainable code.

### HTML

- Use semantic HTML5 elements.
- Maintain a logical document structure.
- Use meaningful class names where custom CSS is necessary.
- Include appropriate SEO metadata.
- Add descriptive image alt attributes.

### Tailwind CSS

- Use Tailwind utility classes for the majority of styling.
- Use the CDN/browser version.
- Avoid introducing a separate CSS build pipeline.
- Use custom CSS only when Tailwind utilities are insufficient.

### JavaScript

Use vanilla JavaScript for:

- Mobile navigation.
- Scroll interactions.
- Interactive components.
- Lightweight animations.
- Other necessary functionality.

Avoid unnecessary JavaScript.

---

## 8. SEO and Performance

Implement basic technical SEO:

- Descriptive page title.
- Meta description.
- Open Graph metadata.
- Semantic headings.
- Descriptive links.
- Appropriate image attributes.

Optimize the website for:

- Fast loading.
- Minimal dependencies.
- Efficient assets.
- Good accessibility.
- Mobile performance.

Do not load unnecessary libraries.

---

## 9. Quality Assurance

After implementation, inspect the complete website.

Verify:

1. The HTML structure is valid.
2. Tailwind CSS loads correctly.
3. The website renders without requiring React or a build process.
4. Navigation works.
5. All internal links work.
6. External links point to valid destinations.
7. Mobile layouts are usable.
8. There are no obvious JavaScript errors.
9. No placeholder text remains.
10. No fabricated personal information exists.
11. The design is visually consistent.
12. The website accurately represents Lawal Suleiman.

If browser automation or screenshot inspection tools are available, use them to inspect the actual rendered website.

Fix discovered issues before considering the task complete.

---

## 10. Autonomous Agent Behaviour

You are expected to behave as an autonomous software development agent.

You must:

- Research before implementing.
- Make independent design decisions.
- Create the required directories and files.
- Implement the complete website.
- Inspect your implementation.
- Identify and fix problems.
- Avoid asking unnecessary questions.
- Avoid stopping after producing an implementation plan.
- Avoid creating generic placeholder content.
- Avoid modifying unrelated files.

If a research source is inaccessible, continue using other available sources.

If an asset is unavailable, create an appropriate design alternative rather than blocking the entire project.

If a particular feature cannot be implemented reliably, prioritize a functional and polished alternative.

---

## 11. Final Deliverables

The completed work must include:

1. A fully implemented portfolio website inside the `website/` directory.
2. A clean and organized project structure.
3. A functional `index.html`.
4. Supporting CSS and JavaScript files where necessary.
5. A README explaining how to run the website.
6. A concise summary of the research findings.
7. A list of implemented features.
8. A report of completed quality checks.

### Final Instruction

Your first responsibility is to discover who Lawal Suleiman is.

Your second responsibility is to translate that understanding into a distinctive professional website.

Your third responsibility is to implement, inspect, and refine that website until it is presentable as a real professional portfolio.

Do not build a website that could belong to any random developer.

Build a website that represents Lawal Suleiman.

**Start with research. Then create the `website` folder. Then build the complete portfolio.**
