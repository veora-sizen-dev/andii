# Skills Marketplace

A modern, responsive web application for discovering and uploading AI skills. Browse 354+ skills from multiple repositories, filter by source, search by name or description, and upload directly to your Manus account.

## Features

- **Extensive Skill Catalog**: 354+ skills across 7 repositories including Anthropic, Vercel, and community-maintained collections
- **Advanced Search**: Full-text search across skill names, repositories, and descriptions
- **Repository Filtering**: Quick filter buttons to browse skills by source repository
- **Skill Details**: Each skill displays name, repository, star count, type badge, and description
- **Direct Upload**: One-click upload integration with Manus skill import system
- **GitHub Integration**: Direct links to skill source code on GitHub
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Clean UI**: Minimalist design with Swiss aesthetic and emerald accent colors

## Tech Stack

- **Frontend**: React 19 with TypeScript
- **Styling**: Tailwind CSS 4 with shadcn/ui components
- **Routing**: Wouter (lightweight client-side router)
- **Build Tool**: Vite
- **Data**: Static JSON file with 354+ skills

## Project Structure

```
client/
├── public/
│   └── skills_data.json          # All 354+ skills data
├── src/
│   ├── pages/
│   │   ├── Home.tsx              # Main marketplace page
│   │   └── NotFound.tsx           # 404 page
│   ├── components/               # Reusable UI components
│   ├── contexts/                 # React contexts (theme, etc.)
│   ├── lib/                      # Utility functions
│   ├── App.tsx                   # Main app component with routing
│   ├── main.tsx                  # React entry point
│   └── index.css                 # Global styles and design tokens
├── index.html                    # HTML template
└── package.json                  # Dependencies

server/                           # Placeholder for future backend
shared/                          # Shared types and constants
```

## Getting Started

### Prerequisites

- Node.js 22.13.0 or higher
- pnpm 10.4.1 or higher

### Installation

```bash
# Install dependencies
pnpm install

# Start development server
pnpm dev

# Build for production
pnpm build

# Preview production build
pnpm preview
```

The app will be available at `http://localhost:3000`

## Usage

### Browsing Skills

1. **View All Skills**: The marketplace displays all 354+ skills by default
2. **Search**: Use the search bar to find skills by name, repository, or description
3. **Filter by Repository**: Click repository buttons to view skills from specific sources
4. **View Details**: Each skill card shows the name, repository, star count, and description

### Uploading Skills

1. Click the **Upload** button on any skill card
2. You'll be redirected to the Manus skill import page
3. Follow the import flow to add the skill to your account

### GitHub Integration

- Click the **GitHub icon** on any skill card to view the source code
- Opens in a new tab for easy reference

## Design System

### Color Palette

- **Primary**: Emerald (activation and CTAs)
- **Background**: Off-white to light gray gradient
- **Text**: Slate gray for hierarchy and readability
- **Accents**: Subtle emerald highlights on hover

### Typography

- **Headings**: Playfair Display (serif, bold)
- **Body**: Poppins (sans-serif, regular)
- **Monospace**: Used for repository names and technical details

### Components

All UI components are built with shadcn/ui and Tailwind CSS:
- Button (with variants: default, outline, ghost)
- Card (with hover effects)
- Badge (for skill type and star count)
- Input (search bar with icon)

## Data Structure

Skills are stored in `client/public/skills_data.json` with the following structure:

```json
[
  {
    "name": "skill-name",
    "github_url": "https://github.com/...",
    "import_url": "https://manus.im/app#settings/skills/import?githubUrl=...",
    "repository": "owner/repo",
    "stars": 129077,
    "repo_type": "skills",
    "description": "Optional skill description"
  }
]
```

## Repositories Included

1. **anthropics/skills** (17 skills) - Official Anthropic skills
2. **obra/superpowers** (14 skills) - Agentic skills framework
3. **vercel-labs/agent-skills** (14 skills) - Vercel's official collection
4. **K-Dense-AI/claude-scientific-skills** (1+ skills) - Scientific skills
5. **ComposioHQ/awesome-claude-skills** (multiple skills) - Community collection
6. **BehiSecc/awesome-claude-skills** (curated list) - Curated skills
7. **travisvn/awesome-claude-skills** (curated list) - Community curated

## Features in Detail

### Search Functionality

The search bar filters skills in real-time across:
- Skill name
- Repository name
- Skill description

### Repository Filtering

Quick access buttons for:
- All Repositories (default)
- Individual repository filters
- Dynamic button generation based on available skills

### Skill Cards

Each card displays:
- **Skill Name**: Primary identifier
- **Repository**: Source repository with monospace font
- **Description**: Truncated to 3 lines for readability
- **Badges**: Skill type and GitHub star count
- **Action Buttons**: Upload button and GitHub link

### Responsive Layout

- **Mobile**: Single column grid
- **Tablet**: Two column grid (md breakpoint)
- **Desktop**: Three column grid (lg breakpoint)

## Performance Optimizations

- Static JSON data loading for instant access
- Efficient filtering with JavaScript Set for deduplication
- Memoized repository list to prevent unnecessary re-renders
- CSS transitions for smooth hover effects
- Lazy loading of skill descriptions

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Future Enhancements

- [ ] Skill categories/tags for better organization
- [ ] Sorting options (by stars, name, date added)
- [ ] Favorites/bookmarks feature
- [ ] Skill ratings and reviews
- [ ] Advanced filtering (by type, difficulty, etc.)
- [ ] Backend integration for user-specific data
- [ ] Skill recommendations based on usage
- [ ] Dark mode toggle

## Development

### Code Style

- TypeScript for type safety
- React hooks for state management
- Tailwind CSS utilities for styling
- shadcn/ui components for consistency

### Adding New Skills

To add new skills to the marketplace:

1. Update `client/public/skills_data.json` with new skill entries
2. Maintain the same data structure for consistency
3. Restart the dev server to see changes

### Customization

**Colors**: Edit CSS variables in `client/src/index.css`:
```css
--primary: oklch(0.52 0.16 163.3);  /* Emerald */
--background: oklch(1 0 0);          /* Off-white */
```

**Fonts**: Update Google Fonts import in `client/index.html`

**Layout**: Modify grid breakpoints in `Home.tsx`:
```tsx
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
```

## Deployment

The app is optimized for static hosting:

1. Build: `pnpm build`
2. Deploy the `dist/` directory to any static host
3. Ensure `skills_data.json` is included in the public assets

## License

MIT

## Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues or questions:
- Check existing GitHub issues
- Create a new issue with detailed information
- Include browser and OS information

## Changelog

### v1.1.0 (Current)
- Added 342 new skills from multiple repositories
- Total of 354 skills now available
- Dynamic skill loading from JSON file
- Improved search and filtering performance

### v1.0.0
- Initial release with 12 skills
- Search and filter functionality
- Responsive design
- GitHub integration

---

**Built with ❤️ using React, Tailwind CSS, and shadcn/ui**
