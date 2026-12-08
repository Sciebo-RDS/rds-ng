import { SearchProjectsCommand } from "@common/api/project/ProjectCommands";
import { CommandComposer } from "@common/core/messaging/composers/CommandComposer";
import { ActionState } from "@common/ui/actions/ActionBase";
import { ActionNotifier } from "@common/ui/actions/notifiers/ActionNotifier";
import { OverlayNotifier } from "@common/ui/actions/notifiers/OverlayNotifier";
import { OverlayNotificationType } from "@common/ui/notifications/OverlayNotifications";

import { FrontendCommandAction } from "@/ui/actions/FrontendCommandAction";

/**
 * Action to search for projects across all users of the current host.
 */
export class SearchProjectsAction extends FrontendCommandAction<SearchProjectsCommand, CommandComposer<SearchProjectsCommand>> {
    public prepare(query: string): CommandComposer<SearchProjectsCommand> {
        this.prepareNotifiers();

        this._composer = SearchProjectsCommand.build(this.messageBuilder, query);
        return this._composer;
    }

    protected addDefaultNotifiers(): void {
        this.addNotifier(
            ActionState.Executing,
            new OverlayNotifier(OverlayNotificationType.Info, "Searching projects", "Searching the Bridgit metadata..."),
            true,
        );
        this.addNotifier(
            ActionState.Done,
            new OverlayNotifier(OverlayNotificationType.Success, "Searching projects", "The search has been completed."),
            true,
        );
        this.addNotifier(
            ActionState.Failed,
            new OverlayNotifier(
                OverlayNotificationType.Error,
                "Error searching projects",
                `An error occurred while searching: ${ActionNotifier.MessagePlaceholder}.`,
                true,
            ),
        );
    }
}
