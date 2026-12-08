<script setup lang="ts">
import { storeToRefs } from "pinia";
import Button from "primevue/button";
import Dialog from "primevue/dialog";
import InputText from "primevue/inputtext";
import ScrollPanel from "primevue/scrollpanel";
import { computed, ref } from "vue";

import { ProjectSearchResult } from "@common/data/entities/project/ProjectSearchResult";

import { FrontendComponent } from "@/component/FrontendComponent";
import { useProjectsStore } from "@/data/stores/ProjectsStore";
import { SearchProjectsAction } from "@/ui/actions/project/SearchProjectsAction";

import ProjectsListbox from "@/ui/content/main/projectslist/ProjectsListbox.vue";

const comp = FrontendComponent.inject();
const projStore = useProjectsStore();

const { searchQuery, searchResults } = storeToRefs(projStore);

const query = ref("");
const selectedResult = ref<ProjectSearchResult | null>(null);
const resultDialogVisible = ref(false);

const isSearching = computed(() => !!searchQuery.value);

function onSearch(): void {
    const term = query.value.trim();
    if (!term) {
        projStore.clearSearch();
        return;
    }
    const action = new SearchProjectsAction(comp);
    action.prepare(term);
    action.execute();
}

function onClear(): void {
    query.value = "";
    projStore.clearSearch();
}

function onSelect(result: ProjectSearchResult): void {
    selectedResult.value = result;
    resultDialogVisible.value = true;
}

function metadataEntries(result: ProjectSearchResult): { key: string; value: string }[] {
    const entries: { key: string; value: string }[] = [];

    for (const obj of result.metadata ?? []) {
        for (const [key, value] of Object.entries(obj.value ?? {})) {
            if (value == null || value === "") {
                continue;
            }
            entries.push({ key, value: String(value) });
        }
    }

    return entries;
}
</script>

<template>
    <div class="flex flex-col h-full w-full">
        <div class="flex gap-x-2 p-2 items-center">
            <InputText
                v-model="query"
                type="text"
                placeholder="Search Bridgit metadata..."
                class="w-full"
                @keyup.enter="onSearch"
            />
            <Button icon="material-icons-outlined mi-search" aria-label="Search" title="Search" @click="onSearch" />
            <Button
                v-if="isSearching"
                icon="material-icons-outlined mi-close"
                aria-label="Clear search"
                title="Clear search"
                text
                @click="onClear"
            />
        </div>

        <div v-if="!isSearching" class="flex-1 min-h-0">
            <ProjectsListbox />
        </div>

        <ScrollPanel v-else class="flex-1 min-h-0">
            <div v-if="searchResults.length > 0" class="flex flex-col gap-1 p-2">
                <button
                    v-for="result in searchResults"
                    :key="result.project_id"
                    type="button"
                    class="flex flex-col text-left p-3 rounded-lg border border-[var(--p-surface-200)] hover:border-[var(--p-primary-300)] cursor-pointer"
                    @click="onSelect(result)"
                >
                    <span class="font-bold">{{ result.title }}</span>
                    <span class="r-text-gray text-sm">{{ result.owner_name }}{{ result.is_owner ? " (you)" : "" }}</span>
                    <span v-if="result.description" class="text-sm text-pretty">{{ result.description }}</span>
                </button>
            </div>
            <div v-else class="r-text-caption-big r-small-caps grid justify-center py-8">No results</div>
        </ScrollPanel>

        <Dialog v-model:visible="resultDialogVisible" modal :header="selectedResult?.title ?? ''" :style="{ width: '40vw' }">
            <template #default>
                <div v-if="selectedResult" class="flex flex-col gap-3">
                    <div>
                        <span class="r-text-caption-big r-small-caps">Owner</span>
                        <p class="m-0">{{ selectedResult.owner_name }}{{ selectedResult.is_owner ? " (you)" : "" }}</p>
                    </div>

                    <div v-if="selectedResult.description">
                        <span class="r-text-caption-big r-small-caps">Description</span>
                        <p class="m-0 text-pretty">{{ selectedResult.description }}</p>
                    </div>

                    <div>
                        <span class="r-text-caption-big r-small-caps">Metadata</span>
                        <div v-if="metadataEntries(selectedResult).length > 0" class="flex flex-col gap-1 mt-1">
                            <div
                                v-for="entry in metadataEntries(selectedResult)"
                                :key="entry.key"
                                class="grid grid-cols-[10rem_1fr] gap-x-2 text-sm border-b border-[var(--p-surface-100)] py-1"
                            >
                                <span class="font-semibold">{{ entry.key }}</span>
                                <span class="text-pretty">{{ entry.value }}</span>
                            </div>
                        </div>
                        <p v-else class="m-0 text-sm r-text-gray">No metadata has been entered.</p>
                    </div>
                </div>
            </template>
        </Dialog>
    </div>
</template>

<style scoped lang="scss"></style>
