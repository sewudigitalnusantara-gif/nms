<?php

namespace App\Modules\System\Http\Controllers;

use Inertia\Inertia;
use Inertia\Response;

final class FoundationController
{
    public function __invoke(): Response
    {
        abort_unless(app()->environment('local', 'testing'), 404);

        return Inertia::render('Foundation', [
            'projectName' => config('app.name'),
            'phase' => 'S0-003-A',
            'displayTimezone' => config('nms.display_timezone'),
        ]);
    }
}
