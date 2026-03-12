<template>
    <div class="nk-app-root">
        <!-- main @s -->
        <div class="nk-main">
            <!-- sidebar @s -->
            <div
                class="nk-sidebar is-light nk-sidebar-fixed is-light"
                data-content="sidebarMenu"
            >
                <div class="nk-sidebar-element nk-sidebar-head">
                    <div class="nk-sidebar-brand">
                        <a
                            href="html/index.html"
                            class="logo-link nk-sidebar-logo"
                        >
                            <img
                                class="logo-light logo-img"
                                src="/images/logo.png"
                                srcset="/images/logo2x.png 2x"
                                alt="logo"
                            />
                            <img
                                class="logo-dark logo-img"
                                src="/images/logo-dark.png"
                                srcset="/images/logo-dark2x.png 2x"
                                alt="logo-dark"
                            />
                            <img
                                class="logo-small logo-img logo-img-small"
                                src="/images/logo-small.png"
                                srcset="/images/logo-small2x.png 2x"
                                alt="logo-small"
                            />
                        </a>
                    </div>
                    <div class="nk-menu-trigger me-n2">
                        <a
                            href="#"
                            class="nk-nav-toggle nk-quick-nav-icon d-xl-none"
                            data-target="sidebarMenu"
                            ><em class="icon ni ni-arrow-left"></em
                        ></a>
                    </div>
                </div>
                <MainMenu />
            </div>
            <!-- sidebar @e -->
            <!-- wrap @s -->
            <div class="nk-wrap">
                <!-- main header @s -->
                <div class="nk-header is-light nk-header-fixed is-light">
                    <div class="container-xl wide-xl">
                        <div class="nk-header-wrap">
                            <div class="nk-menu-trigger d-xl-none ms-n1 me-3">
                                <a
                                    href="#"
                                    class="nk-nav-toggle nk-quick-nav-icon"
                                    data-target="sidebarMenu"
                                    ><em class="icon ni ni-menu"></em
                                ></a>
                            </div>
                            <div class="nk-header-brand d-xl-none">
                                <a href="html/index.html" class="logo-link">
                                    <img
                                        class="logo-light logo-img"
                                        src="/images/logo.png"
                                        srcset="/images/logo2x.png 2x"
                                        alt="logo"
                                    />
                                    <img
                                        class="logo-dark logo-img"
                                        src="/images/logo-dark.png"
                                        srcset="/images/logo-dark2x.png 2x"
                                        alt="logo-dark"
                                    />
                                </a>
                            </div>
                            <div class="nk-header-menu is-light">
                                <div class="nk-header-menu-inner">
                                    <!-- Menu -->
                                    <ul class="nk-menu nk-menu-main">
                                        <li class="nk-menu-item has-sub">
                                            <a
                                                href="#"
                                                class="nk-menu-link nk-menu-toggle"
                                            >
                                                <span class="nk-menu-text"
                                                    >Mastercard</span
                                                >
                                            </a>
                                        </li>
                                        <!-- .nk-menu-item -->
                                        <li class="nk-menu-item has-sub">
                                            <router-link
                                                to="/billing-invoice"
                                                class="nk-menu-link nk-menu-toggle"
                                            >
                                                <span class="nk-menu-text"
                                                    >Billing Invoice</span
                                                >
                                            </router-link>
                                        </li>

                                        <!-- .nk-menu-item -->
                                        <li class="nk-menu-item has-sub"
                                        >
                                            <a
                                                href="#"
                                                class="nk-menu-link nk-menu-toggle"
                                            >
                                                <span class="nk-menu-text"
                                                    >{{ countryCode }}</span
                                                >
                                            </a>
                                        </li>
                                        <!-- .nk-menu-item -->
                                        <!-- .nk-menu-item -->
                                        <li class="nk-menu-item">
                                            <a href="#" class="nk-menu-link">
                                                <span class="nk-menu-text"
                                                    >{{clientName}}</span
                                                >
                                            </a>
                                        </li>
                                    </ul>
                                    <!-- Menu -->
                                </div>
                            </div>
                            <!-- .nk-header-menu -->
                            <UserMenu />
                        </div>
                        <!-- .nk-header-wrap -->
                    </div>
                    <!-- .container-fliud -->
                </div>
                <!-- main header @e -->
                <!-- content @s -->
                <div class="nk-content nk-content-fluid">
                    <div class="container-xl wide-xl">
                        <div class="nk-content-body">
                            <div class="nk-block-head nk-block-head-sm">
                                <div class="nk-block-between">
                                    <div class="nk-block-head-content">
                                        <h3 class="nk-block-title page-title">
                                            Invoice Verification
                                        </h3>
                                        <div>
                                            <span
                                                class="badge bg-warning text-dark"
                                                >Pending</span
                                            >
                                            = Awaiting manual review
                                        </div>
                                        <div>
                                            <span class="badge bg-success"
                                                >Completed</span
                                            >
                                            = Invoice matched with billing
                                            manual
                                        </div>
                                        <br></br>
                                        <div
                                            class="nk-block-des text-soft"
                                        >
                                            <p>
                                                You have
                                                <span class="text-info">
                                                    {{ invoiceStatusCounts.pending }}
                                                </span>
                                                 invoice(s) penging review and
                                                <span class="text-primary">
                                                    {{invoiceStatusCounts.completed}}
                                                </span>
                                                completed.
                                            </p>
                                        </div>
                                    </div>
                                    <!-- .nk-block-head-content -->
                                </div>
                                <!-- .nk-block-between -->
                            </div>
                            <!-- .nk-block-head -->
                            <div class="nk-block">
                                <div class="card card-stretch">
                                    <div class="card-inner-group">
                                        <div
                                            class="card-inner position-relative card-tools-toggle"
                                        >
                                            <div class="card-title-group">
                                                <div class="card-tools">
                                                    <div
                                                        class="form-inline flex-nowrap gx-3"
                                                    >
                                                        <div class="card-title">
                                                            <h6 class="title">
                                                                List of invoice
                                                                for manual
                                                                review
                                                            </h6>
                                                        </div>
                                                    </div>
                                                    <!-- .form-inline -->
                                                </div>
                                                <!-- .card-tools -->

                                                <div class="card-tools me-n1">
                                                    <ul
                                                        class="btn-toolbar gx-1"
                                                    >
                                                        <li
                                                            class="btn-toolbar-sep"
                                                        ></li>
                                                        <!-- li -->
                                                        <li>
                                                            <div
                                                                class="toggle-wrap"
                                                            >
                                                                <a
                                                                    href="#"
                                                                    class="btn btn-icon btn-trigger toggle"
                                                                    data-target="cardTools"
                                                                    ><em
                                                                        class="icon ni ni-menu-right"
                                                                    ></em
                                                                ></a>
                                                                <div
                                                                    class="toggle-content"
                                                                    data-content="cardTools"
                                                                >
                                                                    <ul
                                                                        class="btn-toolbar gx-1"
                                                                    >
                                                                        <li
                                                                            class="toggle-close"
                                                                        >
                                                                            <a
                                                                                href="#"
                                                                                class="btn btn-icon btn-trigger toggle"
                                                                                data-target="cardTools"
                                                                                ><em
                                                                                    class="icon ni ni-arrow-left"
                                                                                ></em
                                                                            ></a>
                                                                        </li>
                                                                        <!--li-->
                                                                        <li>
                                                                            <div class="dropdown">
                                                                                <a
                                                                                href="#"
                                                                                class="btn btn-trigger btn-icon dropdown-toggle"
                                                                                data-bs-toggle="dropdown"
                                                                                >
                                                                                <div :class="['dot', { 'dot-primary': hasActiveFilters }]"></div>
                                                                                <em class="icon ni ni-filter-alt"></em>
                                                                                </a>

                                                                                <div class="filter-wg dropdown-menu dropdown-menu-xl dropdown-menu-end">
                                                                                <div class="dropdown-head">
                                                                                    <span class="sub-title dropdown-title">Filter</span>
                                                                                    <div class="dropdown">
                                                                                    <a href="#" class="btn btn-sm btn-icon">
                                                                                        <em class="icon ni ni-more-h"></em>
                                                                                    </a>
                                                                                    </div>
                                                                                </div>

                                                                                <div class="dropdown-body dropdown-body-rg">
                                                                                    <div class="row gx-6 gy-3">
                                                                                    <!-- Status (optionnel; mappe sur selectedStatus existant) -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Status</label>
                                                                                        <select v-model="selectedStatus" class="form-select">
                                                                                            <option value="all">All</option>
                                                                                            <option value="pending">Pending</option>
                                                                                            <option value="completed">Completed</option>
                                                                                        </select>
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Invoice Number (exact ou CSV) -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Invoice Number</label>
                                                                                        <input
                                                                                            v-model="filters.invoice_number"
                                                                                            type="text"
                                                                                            class="form-control"
                                                                                            placeholder="ex: 12345 ou 123,456,789"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Billing Cycle Date range -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Billing Date From</label>
                                                                                        <input
                                                                                            v-model="filters.billing_cycle_date_start"
                                                                                            type="date"
                                                                                            class="form-control"
                                                                                        />
                                                                                        </div>
                                                                                    </div>
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Billing Date To</label>
                                                                                        <input
                                                                                            v-model="filters.billing_cycle_date_end"
                                                                                            type="date"
                                                                                            class="form-control"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Service Code -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Service Code</label>
                                                                                        <input
                                                                                            v-model="filters.service_code"
                                                                                            type="text"
                                                                                            class="form-control"
                                                                                            placeholder="ex: AB12"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Service Code Desc (contains) -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Service Code Desc (contains)</label>
                                                                                        <input
                                                                                            v-model="filters.service_code_desc_contains"
                                                                                            type="text"
                                                                                            class="form-control"
                                                                                            placeholder="ex: Purchase"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Event ID -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Event ID</label>
                                                                                        <input
                                                                                            v-model="filters.event_id"
                                                                                            type="text"
                                                                                            class="form-control"
                                                                                            placeholder="ex: 2QN1011"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Event Description (contains) -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Event Description (contains)</label>
                                                                                        <input
                                                                                            v-model="filters.event_description_contains"
                                                                                            type="text"
                                                                                            class="form-control"
                                                                                            placeholder="ex: domestique"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Rate min / max -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Rate ≥</label>
                                                                                        <input
                                                                                            v-model="filters.rate_min"
                                                                                            type="number"
                                                                                            step="any"
                                                                                            class="form-control"
                                                                                            placeholder="0.0001"
                                                                                        />
                                                                                        </div>
                                                                                    </div>
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Rate ≤</label>
                                                                                        <input
                                                                                            v-model="filters.rate_max"
                                                                                            type="number"
                                                                                            step="any"
                                                                                            class="form-control"
                                                                                            placeholder="0.01"
                                                                                        />
                                                                                        </div>
                                                                                    </div>

                                                                                    <!-- Total charge min / max -->
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Total ≥</label>
                                                                                        <input
                                                                                            v-model="filters.total_min"
                                                                                            type="number"
                                                                                            step="any"
                                                                                            class="form-control"
                                                                                            placeholder="0"
                                                                                        />
                                                                                        </div>
                                                                                    </div>
                                                                                    <div class="col-6">
                                                                                        <div class="form-group">
                                                                                        <label class="overline-title overline-title-alt">Total ≤</label>
                                                                                        <input
                                                                                            v-model="filters.total_max"
                                                                                            type="number"
                                                                                            step="any"
                                                                                            class="form-control"
                                                                                            placeholder="1000"
                                                                                        />
                                                                                        </div>
                                                                                    </div>
                                                                                    <!-- Actions -->
                                                                                    <div class="col-12">
                                                                                        <div class="form-grou">
                                                                                        <button type="button" class="btn btn-secondary" @click="applyFilters">Filter</button>
                                                                                        </div>
                                                                                    </div>
                                                                                    </div>
                                                                                </div>

                                                                                <div class="dropdown-foot between">
                                                                                    <a class="clickable" href="#" @click.prevent="resetFilters">Reset Filter</a>
                                                                                </div>
                                                                                </div>
                                                                            </div>
                                                                        </li>
                                                                        <li>
                                                                            <div class="dropdown">
                                                                                <a
                                                                                href="#"
                                                                                class="btn btn-trigger btn-icon dropdown-toggle"
                                                                                data-bs-toggle="dropdown"
                                                                                role="button"
                                                                                :aria-label="`Filter status: ${statusLabel}`"
                                                                                aria-haspopup="true"
                                                                                aria-expanded="false"
                                                                                >
                                                                                <em class="icon ni ni-setting"></em>
                                                                                </a>

                                                                                <div class="dropdown-menu dropdown-menu-xs dropdown-menu-end">
                                                                                <ul class="link-check">
                                                                                    <li class="px-3 pb-1"><span class="text-muted small">Show</span></li>

                                                                                    <!-- All -->
                                                                                    <li :class="{ active: selectedStatus === 'all' }">
                                                                                    <a
                                                                                        href="#"
                                                                                        role="menuitemradio"
                                                                                        :aria-checked="selectedStatus === 'all'"
                                                                                        @click.prevent="setStatus('all')"
                                                                                    >
                                                                                        All
                                                                                        <span class="badge bg-outline ms-2">{{ totalCount }}</span>
                                                                                    </a>
                                                                                    </li>

                                                                                    <!-- Pending -->
                                                                                    <li :class="{ active: selectedStatus === 'pending', disabled: pendingCount === 0 }">
                                                                                    <a
                                                                                        href="#"
                                                                                        role="menuitemradio"
                                                                                        :aria-checked="selectedStatus === 'pending'"
                                                                                        :aria-disabled="pendingCount === 0"
                                                                                        @click.prevent="pendingCount === 0 ? null : setStatus('pending')"
                                                                                    >
                                                                                        Pending
                                                                                        <span class="badge bg-outline ms-2">{{ pendingCount }}</span>
                                                                                    </a>
                                                                                    </li>

                                                                                    <!-- Completed -->
                                                                                    <li :class="{ active: selectedStatus === 'completed', disabled: completedCount === 0 }">
                                                                                    <a
                                                                                        href="#"
                                                                                        role="menuitemradio"
                                                                                        :aria-checked="selectedStatus === 'completed'"
                                                                                        :aria-disabled="completedCount === 0"
                                                                                        @click.prevent="completedCount === 0 ? null : setStatus('completed')"
                                                                                    >
                                                                                        Completed
                                                                                        <span class="badge bg-outline ms-2">{{ completedCount }}</span>
                                                                                    </a>
                                                                                    </li>
                                                                                </ul>
                                                                                </div>
                                                                            </div>
                                                                        </li>
                                                                        <!-- li -->
                                                                    </ul>
                                                                    <!-- .btn-toolbar -->
                                                                </div>
                                                                <!-- .toggle-content -->
                                                            </div>
                                                            <!-- .toggle-wrap -->
                                                        </li>
                                                        <!-- li -->
                                                    </ul>
                                                    <!-- .btn-toolbar -->
                                                </div>
                                                <!-- .card-tools -->
                                            </div>
                                        </div>
                                        <!-- .card-inner -->
                                        <div class="card-inner p-0">
                                            <table class="table table-tranx">
                                                <thead>
                                                    <tr class="tb-tnx-head">
                                                        <th class="tb-tnx-id">
                                                            <span class=""
                                                                >Event id</span
                                                            >
                                                        </th>
                                                        <th class="tb-tnx-info">
                                                            <span
                                                                class="tb-tnx-desc d-none d-sm-inline-block"
                                                            >
                                                                <span
                                                                    >Event
                                                                    description</span
                                                                >
                                                            </span>
                                                            <span
                                                                class="tb-tnx-date d-md-inline-block d-none"
                                                            >
                                                                <span
                                                                    class="d-md-none"
                                                                    >Calculation</span
                                                                >
                                                                <span
                                                                    class="d-none d-md-block"
                                                                >
                                                                    <span
                                                                        >Billing
                                                                        cycle
                                                                        date</span
                                                                    >
                                                                    <span
                                                                        >Rate</span
                                                                    >
                                                                </span>
                                                            </span>
                                                        </th>
                                                        <th
                                                            class="tb-tnx-amount is-alt"
                                                        >
                                                            <span
                                                                class="tb-tnx-total"
                                                                >Total</span
                                                            >
                                                            <span
                                                                class="tb-tnx-status d-none d-md-inline-block"
                                                                >Status</span
                                                            >
                                                        </th>
                                                        <th
                                                            class="tb-tnx-action"
                                                        >
                                                            <span>&nbsp;</span>
                                                        </th>
                                                    </tr>
                                                    <!-- tb-tnx-item -->
                                                </thead>
                                                <tbody>
                                                    <template
                                                        v-for="invoice in paginatedInvoices"
                                                        :key="invoice.invoice_id"
                                                    >
                                                        <tr class="tb-tnx-item">
                                                            <td
                                                                class="tb-tnx-id"
                                                            >
                                                                <router-link
                                                                    :to="`/invoice-comparator/${countryCode}/${clientName}/${invoice.event_id}/${invoice.invoice_id}`"
                                                                >
                                                                    <span>{{
                                                                        invoice.event_id
                                                                    }}</span>
                                                                </router-link>
                                                            </td>
                                                            <td
                                                                class="tb-tnx-info"
                                                            >
                                                                <div
                                                                    class="tb-tnx-desc"
                                                                >
                                                                    <span
                                                                        class="title"
                                                                        >{{
                                                                            invoice.description
                                                                        }}</span
                                                                    >
                                                                </div>
                                                                <div
                                                                    class="tb-tnx-date"
                                                                >
                                                                    <span
                                                                        class="date"
                                                                        >{{
                                                                            invoice.invoice_date
                                                                        }}</span
                                                                    >
                                                                    <span
                                                                        class="amount"
                                                                        >{{
                                                                            invoice.rate
                                                                        }}</span
                                                                    >
                                                                </div>
                                                            </td>
                                                            <td
                                                                class="tb-tnx-amount is-alt"
                                                            >
                                                                <div
                                                                    class="tb-tnx-total"
                                                                >
                                                                    <span
                                                                        class="amount"
                                                                        >{{
                                                                            invoice.currency
                                                                        }}
                                                                        {{
                                                                            invoice.total
                                                                        }}</span
                                                                    >
                                                                </div>
                                                                <div
                                                                    class="tb-tnx-status"
                                                                >
                                                                    <span
                                                                        class="badge badge-dot"
                                                                        :class="invoice.status === 'pending' ? 'bg-warning' : 'bg-success'"
                                                                    >
                                                                        {{ invoice.status }}
                                                                    </span>
                                                                </div>
                                                            </td>
                                                            <td
                                                                class="tb-tnx-action"
                                                            >
                                                                <div
                                                                    class="dropdown"
                                                                >
                                                                    <a
                                                                        class="text-soft dropdown-toggle btn btn-icon btn-trigger"
                                                                        data-bs-toggle="dropdown"
                                                                        ><em
                                                                            class="icon ni ni-more-h"
                                                                        ></em
                                                                    ></a>
                                                                    <div
                                                                        class="dropdown-menu dropdown-menu-end dropdown-menu-xs"
                                                                    >
                                                                        <ul
                                                                            class="link-list-plain"
                                                                        >
                                                                            <li>
                                                                                <router-link
                                                                                    :to="`/invoice-comparator/${countryCode}/${clientName}/${invoice.event_id}/${invoice.invoice_id}`"
                                                                                ><em
                                                                                        class="icon ni ni-eye"
                                                                                    ></em
                                                                                    >View
                                                                                </router-link>
                                                                            </li>
                                                                            <li>
                                                                               <!--<a
                                                                                    href="#"
                                                                                    ><em
                                                                                        class="icon ni ni-edit"
                                                                                    ></em
                                                                                    >Edit</a
                                                                                >--> 
                                                                            </li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </td>
                                                        </tr>
                                                        <!-- tb-tnx-item -->
                                                    </template>
                                                </tbody>
                                            </table>
                                        </div>
                                        <!-- .card-inner -->
                                    </div>

                                    <div v-if="totalPages > 0" class="card-inner">
                                        <div class="nk-block-between-md g-3">
                                            <div class="g">
                                            <nav aria-label="Invoice pagination">
                                                <ul class="pagination justify-content-center justify-content-md-start">
                                                <!-- Prev -->
                                                <li class="page-item" :class="{ disabled: currentPage <= 1 }">
                                                    <a
                                                    class="page-link"
                                                    href="#"
                                                    @click.prevent="goPrev"
                                                    aria-label="Previous"
                                                    :aria-disabled="currentPage <= 1"
                                                    >
                                                    Prev
                                                    </a>
                                                </li>

                                                <!-- Pages -->
                                                <li
                                                    v-for="p in visiblePages"
                                                    :key="'p-' + p"
                                                    class="page-item"
                                                    :class="{
                                                    active: typeof p === 'number' && currentPage === p,
                                                    disabled: p === '...'
                                                    }"
                                                >
                                                    <a
                                                    v-if="typeof p === 'number'"
                                                    class="page-link"
                                                    href="#"
                                                    @click.prevent="goToPage(p)"
                                                    :aria-current="currentPage === p ? 'page' : undefined"
                                                    >
                                                    {{ p }}
                                                    </a>
                                                    <span v-else class="page-link" role="separator" aria-hidden="true">…</span>
                                                </li>

                                                <!-- Next -->
                                                <li class="page-item" :class="{ disabled: currentPage >= totalPages }">
                                                    <a
                                                    class="page-link"
                                                    href="#"
                                                    @click.prevent="goNext"
                                                    aria-label="Next"
                                                    :aria-disabled="currentPage >= totalPages"
                                                    >
                                                    Next
                                                    </a>
                                                </li>
                                                </ul>
                                            </nav>
                                            </div>

                                            <div class="g">
                                            <div class="pagination-goto d-flex justify-content-center justify-content-md-start gx-3 align-items-center">
                                                <div>Page</div>
                                                <div>
                                                <div class="dropdown">
                                                    <a
                                                    href="#"
                                                    class="btn btn-outline-light dropdown-toggle"
                                                    data-bs-toggle="dropdown"
                                                    role="button"
                                                    aria-haspopup="true"
                                                    aria-expanded="false"
                                                    >
                                                    {{ currentPage }}
                                                    </a>
                                                    <div
                                                    class="dropdown-menu"
                                                    style="max-height: 200px; overflow-y: auto; min-width: 100px;"
                                                    >
                                                    <a
                                                        v-for="n in totalPages"
                                                        :key="'dd-' + n"
                                                        href="#"
                                                        class="dropdown-item"
                                                        @click.prevent="goToPage(n)"
                                                    >
                                                        {{ n }}
                                                    </a>
                                                    </div>
                                                </div>
                                                </div>
                                                <div>of {{ totalPages }}</div>
                                            </div>
                                            <!-- (optionnel) petite ligne de résumé -->
                                            <div class="text-muted mt-1 small">{{ rangeText }}</div>
                                            </div><!-- .pagination-goto -->
                                        </div><!-- .nk-block-between -->
                                    </div><!-- .card-inner -->

                                    <!-- .card-inner-group -->
                                </div>
                                <!-- .card -->
                            </div>
                            <!-- .nk-block -->
                        </div>
                    </div>
                </div>
                <!-- content @e -->
                <!-- footer @s -->
                <div class="nk-footer">
                    <div class="container-xl wide-xl">
                        <div class="nk-footer-wrap">
                            <div class="nk-footer-copyright">
                                &copy; 2026 CFS Africa
                            </div>
                        </div>
                    </div>
                </div>
                <!-- footer @e -->
            </div>
            <!-- wrap @e -->
        </div>
        <!-- main @e -->
    </div>
    <!-- app-root @e -->
     <!-- @@ Profile Edit Modal @e -->
    <div class="modal fade" role="dialog" id="invoice-summary">
        <div
            class="modal-dialog modal-dialog-centered modal-lg"
            role="document"
        >
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-lg">
                    <h5 class="title">Invoice Summary</h5>
                    <ul class="nk-nav nav nav-tabs">
                        <li class="nav-item">
                            <a
                                class="nav-link active"
                                data-bs-toggle="tab"
                                href="#personal"
                                >Informations</a
                            >
                        </li>
                    </ul>
                    <!-- .nav-tabs -->
                    <div class="tab-content">
                        <div class="tab-pane active" id="personal">
                            <div class="card" v-if="invoiceSummary">
                                <ul
                                    class="data-list is-compact"
                                >
                                    <li class="data-item">
                                        <div class="data-col">
                                            <div
                                                class="data-label"
                                            >
                                                Uploaded By
                                            </div>
                                            <div
                                                class="data-value"
                                            >
                                                {{
                                                    invoiceSummary.company
                                                }}
                                            </div>
                                        </div>
                                    </li>
                                    <li class="data-item">
                                        <div class="data-col">
                                            <div
                                                class="data-label"
                                            >
                                                Date of Invoice
                                            </div>
                                            <div
                                                class="data-value"
                                            >
                                                {{
                                                    new Date(
                                                        invoiceSummary.date_of_upload,
                                                    ).toLocaleString()
                                                }}
                                            </div>
                                        </div>
                                    </li>
                                    <li class="data-item">
                                        <div class="data-col">
                                            <div
                                                class="data-label"
                                            >
                                                ICA Number
                                            </div>
                                            <div
                                                class="data-value"
                                            >
                                                {{ invoiceSummary.ica_number }}
                                            </div>
                                        </div>
                                    </li>
                                    <li class="data-item">
                                        <div class="data-col">
                                            <div
                                                class="data-label"
                                            >
                                               Number of lines
                                            </div>
                                            <div
                                                class="data-value"
                                            >
                                                {{ invoiceSummary.number_of_lines }}
                                            </div>
                                        </div>
                                    </li>
                                </ul>
                            </div>
                        </div>
                        <!-- .tab-pane -->
                    </div>
                    <!-- .tab-content -->
                </div>
                <!-- .modal-body -->
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modal-dialog -->
    </div>
    <!-- .modal -->
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, watch, computed } from "vue";
import { useRoute } from "vue-router";
import { InvoiceService } from "../../shared/service/InvoiceService";
import { MetaDataService } from "../../shared/service/MetaDataService";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";

const loading = ref(true);
const error = ref<string | null>(null);

const route = useRoute();

const { getInvoicesByClient, getInvoiceStatusCounts, getInvoiceSummary } = InvoiceService();
const { getExistingCountry } = MetaDataService();

const countryCode = route.params.country_code as string;
const clientName = route.params.client as string;

const existingCountries = ref<Array<{ code: string; name: string }>>([]);
const selectedStatus = ref<string>("all");
const invoiceStatusCounts = ref<{ pending: number; completed: number }>({ pending: 0, completed: 0 });

interface InvoiceLine {
  invoice_id: number;
  event_id: string;
  invoice_date: string;
  country: string;
  description: string;
  rate: number | null;
  quantity: number | null;
  currency: string;
  total: number | null;
  status: string; // "pending" | "completed" | "no_review"
}

type InvoicesResponse =
  | { items: InvoiceLine[]; total: number; page: number; page_size: number }
  | InvoiceLine[];

// ---------- Filtres ----------
const filters = reactive({
  invoice_number: "",                 // "12345" ou "123,456,789"
  billing_cycle_date_start: "",       // "YYYY-MM-DD"
  billing_cycle_date_end: "",         // "YYYY-MM-DD"
  service_code: "",
  service_code_desc_contains: "",     // contient
  event_id: "",
  event_description_contains: "",     // contient
  rate_min: "",                       // number
  rate_max: "",                       // number
  total_min: "",                      // number
  total_max: "",                      // number
  sort: "",                           // ex: "-total_charge"
});

// ---------- Pagination (serveur) ----------
const currentPage = ref(1);
const pageSize = 10;
const totalItems = ref(0);

// liste affichée = page courante renvoyée par le back
const invoices = ref<InvoiceLine[]>([]);
const paginatedInvoices = computed(() => invoices.value);
const totalPages = computed(() => Math.ceil(totalItems.value / pageSize));

const visiblePages = computed(() => {
  const total = totalPages.value;
  const current = currentPage.value;
  const pages: Array<number | string> = [];

  if (total <= 7) {
    for (let i = 1; i <= total; i++) pages.push(i);
  } else {
    if (current <= 3) {
      pages.push(1, 2, 3, "...", total - 1, total);
    } else if (current >= total - 2) {
      pages.push(1, 2, "...", total - 2, total - 1, total);
    } else {
      pages.push(1, "...", current - 1, current, current + 1, "...", total);
    }
  }
  return pages;
});

const hasActiveFilters = computed(() => {
  const f = { ...filters } as Record<string, unknown>;
  delete f.sort;
  return Object.values(f).some((v) => v !== "" && v !== null && v !== undefined);
});

// ---------- Helpers (affichage statut) ----------
const statusView = (s: string) => {
  switch ((s || "").toLowerCase()) {
    case "pending":   return { label: "Pending",   tone: "warning" };
    case "completed": return { label: "Completed", tone: "success" };
    case "no_review": return { label: "Completed", tone: "success" }; // pas d'entrée review = considéré completed
    default:          return { label: s || "—",    tone: "neutral" };
  }
};

// ---------- Builders / Loaders ----------
function buildParams() {
  const p: Record<string, any> = {
    page: currentPage.value,
    page_size: pageSize,
  };

  // status (NE JAMAIS ENVOYER "all")
  if (selectedStatus.value && selectedStatus.value !== "all") {
    p.status = selectedStatus.value;
  }

  // invoice_number : CSV => __in ; sinon égalité
  if (filters.invoice_number) {
    if (filters.invoice_number.includes(",")) {
      p["invoice_number__in"] = filters.invoice_number;
    } else {
      p["invoice_number"] = filters.invoice_number.trim();
    }
  }

  // billing_cycle_date range / gte / lte
  if (filters.billing_cycle_date_start && filters.billing_cycle_date_end) {
    p["billing_cycle_date__range"] =
      `${filters.billing_cycle_date_start},${filters.billing_cycle_date_end}`;
  } else if (filters.billing_cycle_date_start) {
    p["billing_cycle_date__gte"] = filters.billing_cycle_date_start;
  } else if (filters.billing_cycle_date_end) {
    p["billing_cycle_date__lte"] = filters.billing_cycle_date_end;
  }

  // autres filtres
  if (filters.service_code) p["service_code"] = filters.service_code.trim();
  if (filters.service_code_desc_contains) p["service_code_desc__icontains"] = filters.service_code_desc_contains.trim();
  if (filters.event_id) p["event_id"] = filters.event_id.trim();
  if (filters.event_description_contains) p["event_description__icontains"] = filters.event_description_contains.trim();
  if (filters.rate_min !== "") p["rate__gte"] = Number(filters.rate_min);
  if (filters.rate_max !== "") p["rate__lte"] = Number(filters.rate_max);
  if (filters.total_min !== "") p["total_charge__gte"] = Number(filters.total_min);
  if (filters.total_max !== "") p["total_charge__lte"] = Number(filters.total_max);
  if (filters.sort) p.sort = filters.sort;

  return p;
}

// Pagination robuste : clamp + 1 seul refetch si hors-borne
const loadInvoices = async () => {
  loading.value = true;
  error.value = null;
  try {
    // 1) appel normal
    let res: InvoicesResponse = await getInvoicesByClient(clientName, buildParams());

    // Normalisation
    const unpack = (r: InvoicesResponse) => {
      if (Array.isArray(r)) return { items: r, total: r.length };
      return { items: r.items, total: r.total };
    };
    let { items, total } = unpack(res);

    // 2) clamp si page > maxPage après changement de filtres
    const maxPage = Math.max(1, Math.ceil((total ?? 0) / pageSize));
    if ((total ?? 0) > 0 && currentPage.value > maxPage) {
      currentPage.value = maxPage; // clamp
      res = await getInvoicesByClient(clientName, buildParams()); // refetch une seule fois
      ({ items, total } = unpack(res));
    }

    invoices.value = items;
    totalItems.value = total ?? 0;
  } catch (err: any) {
    error.value = err.message || "Erreur inattendue";
  } finally {
    loading.value = false;
  }
};

const loadInvoiceStatusCounts = async () => {
  try {
    invoiceStatusCounts.value = await getInvoiceStatusCounts(clientName, countryCode);
  } catch (e) {
    console.error("Erreur chargement des stats :", e);
  }
};

const loadCountries = async () => {
  try {
    const result = await getExistingCountry(countryCode);
    existingCountries.value = Object.entries(result).map(([code, name]) => ({
      code,
      name: name as string,
    }));
  } catch (e) {
    console.error("Failed to load country", e);
  }
};

// ---------- Actions UI ----------
function applyFilters() {
  currentPage.value = 1;
  loadInvoices();
}

function resetFilters() {
  Object.assign(filters, {
    invoice_number: "",
    billing_cycle_date_start: "",
    billing_cycle_date_end: "",
    service_code: "",
    service_code_desc_contains: "",
    event_id: "",
    event_description_contains: "",
    rate_min: "",
    rate_max: "",
    total_min: "",
    total_max: "",
    sort: "",
  });
  selectedStatus.value = "all";
  currentPage.value = 1;
  loadInvoices();
}

// ---------- Watchers ----------
watch(selectedStatus, () => {
  currentPage.value = 1;
  loadInvoices();
});
watch(currentPage, loadInvoices);
// (optionnel) si tu veux que le tri déclenche un reload :
watch(() => filters.sort, () => {
  currentPage.value = 1;
  loadInvoices();
});

const invoiceSummary = ref<any>(null);
const loadingSummary = ref(false);
const errorSummary = ref<string | null>(null);

const openInvoiceSummaryModal = async () => {
  try {
    loadingSummary.value = true;
    errorSummary.value = null;
    const data = await getInvoiceSummary();
    invoiceSummary.value = Array.isArray(data) && data.length ? data[0] : data;
  } catch (err: any) {
    errorSummary.value = err.message || "Impossible de charger le résumé";
  } finally {
    loadingSummary.value = false;
  }
};

onMounted(async () => {
  await loadCountries();
  await loadInvoices();
  await loadInvoiceStatusCounts();
});

const goToPage = (n: number) => {
  if (n < 1 || n > totalPages.value || n === currentPage.value) return;
  currentPage.value = n; // le watcher sur currentPage relancera loadInvoices()
};

const goPrev = () => {
  if (currentPage.value > 1) currentPage.value -= 1;
};

const goNext = () => {
  if (currentPage.value < totalPages.value) currentPage.value += 1;
};

// (optionnel) afficher "1–10 of 123"
const rangeText = computed(() => {
  if (!totalItems.value) return "No results";
  const start = (currentPage.value - 1) * pageSize + 1;
  const end = Math.min(currentPage.value * pageSize, totalItems.value);
  return `${start}–${end} of ${totalItems.value}`;
});

// dérivés des compteurs (déjà chargés via loadInvoiceStatusCounts)
const pendingCount = computed(() => invoiceStatusCounts.value.pending || 0);
const completedCount = computed(() => invoiceStatusCounts.value.completed || 0);
const totalCount = computed(() => pendingCount.value + completedCount.value);

// label affiché sur le bouton
const statusLabel = computed(() => {
  switch (selectedStatus.value) {
    case "pending": return "Pending";
    case "completed": return "Completed";
    default: return "All";
  }
});

// centraliser le changement de statut (+ reset page)
const setStatus = (s: "all" | "pending" | "completed") => {
  if (selectedStatus.value === s) return;
  currentPage.value = 1;        // remet la pagination au début
  selectedStatus.value = s;     // ton watcher sur selectedStatus relancera loadInvoices()
};


</script>
