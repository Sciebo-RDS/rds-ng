import { Type } from "class-transformer";

import { LayoutPropertyObject } from "../../../ui/components/propertyeditor/PropertyObjectStore";

import { type ProjectID } from "./Project";

/**
 * A single result of a project search.
 *
 * This only contains data that is safe to expose to other users: in particular,
 * the ``resources_path`` (the location of the actual data) is deliberately not
 * included for foreign projects.
 *
 * @param project_id - The unique project identifier.
 * @param title - The title of the project.
 * @param description - An optional project description.
 * @param owner_name - The display name of the project owner.
 * @param metadata - The project metadata objects.
 * @param is_owner - Whether the project belongs to the user performing the search.
 */
export class ProjectSearchResult {
    public readonly project_id: ProjectID = 0;

    public readonly title: string = "";
    public readonly description: string = "";

    public readonly owner_name: string = "";

    // @ts-ignore
    @Type(() => LayoutPropertyObject)
    public readonly metadata: LayoutPropertyObject[] = [];

    public readonly is_owner: boolean = false;

    public constructor(
        projectID: ProjectID,
        title: string,
        description: string = "",
        ownerName: string = "",
        metadata: LayoutPropertyObject[] = [],
        isOwner: boolean = false,
    ) {
        this.project_id = projectID;
        this.title = title;
        this.description = description;
        this.owner_name = ownerName;
        this.metadata = metadata;
        this.is_owner = isOwner;
    }
}
