<?php

namespace Tests\Feature;

use Inertia\Testing\AssertableInertia as Assert;
use Tests\TestCase;

final class FoundationTest extends TestCase
{
    public function test_development_page_has_no_customer_data(): void
    {
        $this->withoutVite();
        $this->get('/')->assertOk()->assertInertia(fn (Assert $page) => $page
            ->component('Foundation')
            ->where('projectName', 'NMS FTTH')
            ->where('phase', 'S0-003-A')
            ->missing('customers')
        );
    }

    public function test_foundation_page_is_not_available_in_production(): void
    {
        $this->app->instance('env', 'production');
        $this->get('/')->assertNotFound();
    }

    public function test_liveness_endpoint_is_available(): void
    {
        $this->get('/up')->assertOk();
    }

    public function test_integration_flags_are_disabled(): void
    {
        foreach (['device_integration_enabled', 'device_write_enabled', 'remote_console_enabled', 'demo_mode', 'mock_driver_enabled'] as $flag) {
            $this->assertFalse(config('nms.'.$flag));
        }
        $this->assertSame('UTC', config('app.timezone'));
    }
}
