import { defineStore } from "pinia";
import { ref } from "vue";

import { Project, type ProjectID } from "@common/data/entities/project/Project";
import { ProjectSearchResult } from "@common/data/entities/project/ProjectSearchResult";

import { ProjectVolatileStates } from "@/data/entities/project/ProjectVolatileStates.ts";

/**
 * The projects store for all project-specific data.
 *
 * @param projects - List of all projects.
 */
export const useProjectsStore = defineStore("projectsStore", () => {
    const projects = ref<Project[]>([]);
    const activeProject = ref<ProjectID | null | undefined>(undefined);

    const pendingDeletions = ref<ProjectID[]>([]);

    const volatileStates = ref(new ProjectVolatileStates());

    const searchQuery = ref<string>("");
    const searchResults = ref<ProjectSearchResult[]>([]);

    function resolveActiveProject(): Project | undefined {
        if (activeProject) {
            const project = projects.value.find((proj) => proj.project_id === activeProject.value);
            if (project) {
                return project;
            }
        }
        return undefined;
    }

    function markForDeletion(projectID: ProjectID): void {
        if (!pendingDeletions.value.includes(projectID)) {
            pendingDeletions.value = [...pendingDeletions.value, projectID];

            if (activeProject.value === projectID) {
                activeProject.value = undefined;
            }
        }
    }

    function unmarkForDeletion(projectID: ProjectID): void {
        pendingDeletions.value = pendingDeletions.value.filter((elem) => elem != projectID);
    }

    function setSearchResults(query: string, results: ProjectSearchResult[]): void {
        searchQuery.value = query;
        searchResults.value = results;
    }

    function clearSearch(): void {
        searchQuery.value = "";
        searchResults.value = [] as ProjectSearchResult[];
    }

    function reset(): void {
        projects.value = [] as Project[];
        activeProject.value = undefined;

        pendingDeletions.value = [] as ProjectID[];

        volatileStates.value = new ProjectVolatileStates();

        clearSearch();
    }

    function resetPendingDeletions(): void {
        pendingDeletions.value = [] as ProjectID[];
    }

    return {
        projects,
        activeProject,
        pendingDeletions,
        volatileStates,
        searchQuery,
        searchResults,
        resolveActiveProject,
        markForDeletion,
        unmarkForDeletion,
        setSearchResults,
        clearSearch,
        reset,
        resetPendingDeletions
    };
});
