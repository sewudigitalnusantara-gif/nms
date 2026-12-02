<?php

namespace App\Providers;

use Illuminate\Support\ServiceProvider;

final class AppServiceProvider extends ServiceProvider
{
    public function boot(): void
    {
        // No collectors, device connections or scheduled jobs are registered in S0-003-A.
    }
}
