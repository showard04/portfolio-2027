Sloan’s World
Welcome aboard Sloan Air! I’m Sloan Howard, and this is my interactive software engineering portfolio. Swipe your visitor pass through the reader or choose Skip to head straight in.

I designed the site around three objects you might find on my desk.
- Open the laptop to read about GreenLens, an interactive map of environmental risks, and Minecraft Clip Summarizer, a web app that turns gameplay footage into written summaries.
- Browse the Experience folder to read about my work on the Microsoft Store, my AI research at Genentech, and my time as vice president of Michigan ColorStack.
- Flip my profile card for a glimpse of my life outside of software, including amateur boxing and volunteering at a dog shelter.
Select Say hello to view my [résumé](dist/resume.pdf), send me an email, or connect on LinkedIn.
How the pass works
I built the site with HTML, CSS, vanilla JavaScript, and SVG. The visitor pass pivots around the spot where you grab it, bends as you drag it, and flutters when you let go. JavaScript calculates the motion, and CSS transforms animate the individual strips that make up the pass.

Run locally:
1. Clone the repository
2. From the repository root, start a static server with Python 3
3. Run this command in terminal: python3 -m http.server 4173 --directory dist
4. Open localhost:4173. No build step or package installation is required.
