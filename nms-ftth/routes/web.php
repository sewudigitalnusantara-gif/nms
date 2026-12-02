<?php

use App\Modules\System\Http\Controllers\FoundationController;
use Illuminate\Support\Facades\Route;

Route::get('/', FoundationController::class)->name('foundation');
