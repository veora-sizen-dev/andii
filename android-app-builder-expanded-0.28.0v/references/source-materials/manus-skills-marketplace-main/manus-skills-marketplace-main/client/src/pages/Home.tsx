import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { ExternalLink, Search, Upload } from "lucide-react";

interface Skill {
  name: string;
  github_url: string;
  import_url: string;
  repository: string;
  stars: number;
  repo_type: string;
  description?: string;
}

export default function Home() {
  const [skills, setSkills] = useState<Skill[]>([]);
  const [filteredSkills, setFilteredSkills] = useState<Skill[]>([]);
  const [searchTerm, setSearchTerm] = useState("");
  const [selectedRepo, setSelectedRepo] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  // Load skills data
  useEffect(() => {
    fetch('/skills_data.json')
      .then(res => res.json())
      .then(skillsData => {
        setSkills(skillsData);
        setFilteredSkills(skillsData);
        setLoading(false);
      })
      .catch(err => {
        console.error('Failed to load skills:', err);
        setLoading(false);
      });
  }, []);

  // Filter skills based on search term
  useEffect(() => {
    const term = searchTerm.toLowerCase();
    const filtered = skills.filter(
      (skill) =>
        skill.name.toLowerCase().includes(term) ||
        skill.repository.toLowerCase().includes(term) ||
        skill.description?.toLowerCase().includes(term)
    );
    setFilteredSkills(filtered);
  }, [searchTerm, skills]);

  const uniqueRepos = Array.from(new Set(skills.map((s) => s.repository)));
  const selectedRepoSkills = selectedRepo
    ? filteredSkills.filter((s) => s.repository === selectedRepo)
    : filteredSkills;

  const handleUpload = (skill: Skill) => {
    window.open(skill.import_url, "_blank");
  };

  const formatStars = (stars: number) => {
    if (stars >= 1000000) return `${(stars / 1000000).toFixed(1)}M`;
    if (stars >= 1000) return `${(stars / 1000).toFixed(1)}K`;
    return stars.toString();
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-white to-slate-100">
      {/* Header */}
      <header className="sticky top-0 z-40 border-b border-slate-200/50 bg-white/80 backdrop-blur-sm">
        <div className="container py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-slate-900 tracking-tight">
                Skills Marketplace
              </h1>
              <p className="text-sm text-slate-600 mt-1">
                Upload and manage your AI skills
              </p>
            </div>
            <div className="text-right">
              <p className="text-2xl font-bold text-emerald-600">
                {selectedRepoSkills.length}
              </p>
              <p className="text-xs text-slate-600">skills available</p>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container py-12">
        {loading ? (
          <div className="text-center py-20">
            <p className="text-slate-600">Loading skills...</p>
          </div>
        ) : (
          <>
            {/* Search & Filter Section */}
            <div className="mb-12 space-y-6">
              {/* Search Bar */}
              <div className="relative">
                <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-400" />
                <Input
                  placeholder="Search skills by name, repository, or description..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="pl-12 h-12 bg-white border-slate-200 text-slate-900 placeholder:text-slate-500"
                />
              </div>

              {/* Repository Filter */}
              <div className="flex flex-wrap gap-2">
                <Button
                  variant={selectedRepo === null ? "default" : "outline"}
                  onClick={() => setSelectedRepo(null)}
                  className={selectedRepo === null ? "bg-emerald-600 hover:bg-emerald-700" : ""}
                >
                  All Repositories
                </Button>
                {uniqueRepos.map((repo) => (
                  <Button
                    key={repo}
                    variant={selectedRepo === repo ? "default" : "outline"}
                    onClick={() => setSelectedRepo(repo)}
                    size="sm"
                    className={selectedRepo === repo ? "bg-emerald-600 hover:bg-emerald-700" : ""}
                  >
                    {repo}
                  </Button>
                ))}
              </div>
            </div>

            {/* Skills Grid */}
            {selectedRepoSkills.length > 0 ? (
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {selectedRepoSkills.map((skill, index) => (
                  <Card
                    key={`${skill.name}-${skill.repository}-${index}`}
                    className="group relative overflow-hidden border-slate-200 hover:border-emerald-300 hover:shadow-lg transition-all duration-300 bg-white"
                  >
                    <div className="absolute inset-0 bg-gradient-to-br from-emerald-50 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300" />

                    <div className="relative p-6 space-y-4">
                      {/* Header */}
                      <div className="space-y-2">
                        <h3 className="text-lg font-semibold text-slate-900 line-clamp-2">
                          {skill.name}
                        </h3>
                        <p className="text-xs text-slate-600 font-mono">
                          {skill.repository}
                        </p>
                      </div>

                      {/* Description */}
                      {skill.description && (
                        <p className="text-sm text-slate-700 line-clamp-3">
                          {skill.description}
                        </p>
                      )}

                      {/* Metadata */}
                      <div className="flex items-center justify-between pt-2">
                        <div className="flex gap-2">
                          <Badge variant="secondary" className="text-xs">
                            {skill.repo_type}
                          </Badge>
                          <Badge variant="outline" className="text-xs">
                            ⭐ {formatStars(skill.stars)}
                          </Badge>
                        </div>
                      </div>

                      {/* Action Buttons */}
                      <div className="flex gap-2 pt-4">
                        <Button
                          onClick={() => handleUpload(skill)}
                          className="flex-1 bg-emerald-600 hover:bg-emerald-700 text-white gap-2 transition-all duration-200"
                        >
                          <Upload className="w-4 h-4" />
                          Upload
                        </Button>
                        <Button
                          variant="outline"
                          size="icon"
                          asChild
                          className="hover:border-emerald-300 hover:text-emerald-600 transition-colors"
                        >
                          <a href={skill.github_url} target="_blank" rel="noopener noreferrer">
                            <ExternalLink className="w-4 h-4" />
                          </a>
                        </Button>
                      </div>
                    </div>
                  </Card>
                ))}
              </div>
            ) : (
              <div className="text-center py-20">
                <p className="text-slate-600 text-lg">No skills found matching your search.</p>
              </div>
            )}
          </>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-slate-200/50 bg-white/50 backdrop-blur-sm mt-20">
        <div className="container py-8 text-center text-sm text-slate-600">
          <p>Skills Marketplace • Upload and manage your AI skills</p>
        </div>
      </footer>
    </div>
  );
}
