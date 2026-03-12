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
                            <!-- .nk-header-brand -->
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
                                <!-- .nk-fmg-aside -->
                            <div class="nk-fmg-body">
                                <div
                                    class="nk-fmg-body-head d-none d-lg-flex"
                                >
                                    <div class="nk-fmg-search">
                                        <em class="icon ni ni-search"></em>
                                        <input
                                            type="text"
                                            class="form-control border-transparent form-focus-none"
                                            placeholder="Search files, folders"
                                        />
                                    </div>
                                    <div class="nk-fmg-actions">
                                        <ul class="nk-block-tools g-3">
                                            <li>
                                                <div
                                                    class="btn btn-light"
                                                    data-bs-toggle="modal"
                                                    data-bs-target="#profile-edit"
                                                >
                                                    <em
                                                        class="icon ni ni-plus"
                                                    ></em
                                                    ><span
                                                        >Create Folder</span
                                                    >
                                                </div>
                                            </li>
                                            <li>
                                                <a
                                                    href="#file-upload"
                                                    class="btn btn-primary"
                                                    data-bs-toggle="modal"
                                                    ><em
                                                        class="icon ni ni-upload-cloud"
                                                    ></em>
                                                    <span>Upload</span></a
                                                >
                                            </li>
                                        </ul>
                                    </div>
                                </div>
                                <div class="nk-fmg-body-content">
                                    <div
                                        class="nk-block-head nk-block-head-sm"
                                    >
                                        <div
                                            class="nk-block-between position-relative"
                                        >
                                            <div
                                                class="nk-block-head-content"
                                            >
                                                <h3
                                                    class="nk-block-title page-title"
                                                >
                                                    Files
                                                </h3>
                                            </div>
                                            <div
                                                class="nk-block-head-content"
                                            >
                                                <ul
                                                    class="nk-block-tools g-1"
                                                >
                                                    <li class="d-lg-none">
                                                        <a
                                                            href="#"
                                                            class="btn btn-trigger btn-icon search-toggle toggle-search"
                                                            data-target="search"
                                                            ><em
                                                                class="icon ni ni-search"
                                                            ></em
                                                        ></a>
                                                    </li>
                                                    <li class="d-lg-none">
                                                        <div
                                                            class="dropdown"
                                                        >
                                                            <a
                                                                href="#"
                                                                class="btn btn-trigger btn-icon"
                                                                data-bs-toggle="dropdown"
                                                                ><em
                                                                    class="icon ni ni-plus"
                                                                ></em
                                                            ></a>
                                                            <div
                                                                class="dropdown-menu dropdown-menu-end"
                                                            >
                                                                <ul
                                                                    class="link-list-opt no-bdr"
                                                                >
                                                                    <li>
                                                                        <a
                                                                            href="#file-upload"
                                                                            data-bs-toggle="modal"
                                                                            ><em
                                                                                class="icon ni ni-upload-cloud"
                                                                            ></em
                                                                            ><span
                                                                                >Upload
                                                                                File</span
                                                                            ></a
                                                                        >
                                                                    </li>
                                                                    <li>
                                                                        <a
                                                                            href="#"
                                                                            ><em
                                                                                class="icon ni ni-file-plus"
                                                                            ></em
                                                                            ><span
                                                                                >Create
                                                                                File</span
                                                                            ></a
                                                                        >
                                                                    </li>
                                                                    <li>
                                                                        <a
                                                                            href="#"
                                                                            ><em
                                                                                class="icon ni ni-folder-plus"
                                                                            ></em
                                                                            ><span
                                                                                >Create
                                                                                Folder</span
                                                                            ></a
                                                                        >
                                                                    </li>
                                                                </ul>
                                                            </div>
                                                        </div>
                                                    </li>
                                                    <li
                                                        class="d-lg-none me-n1"
                                                    >
                                                        <a
                                                            href="#"
                                                            class="btn btn-trigger btn-icon toggle"
                                                            data-target="files-aside"
                                                            ><em
                                                                class="icon ni ni-menu-alt-r"
                                                            ></em
                                                        ></a>
                                                    </li>
                                                </ul>
                                            </div>
                                            <div
                                                class="search-wrap px-2 d-lg-none"
                                                data-search="search"
                                            >
                                                <div class="search-content">
                                                    <a
                                                        href="#"
                                                        class="search-back btn btn-icon toggle-search"
                                                        data-target="search"
                                                        ><em
                                                            class="icon ni ni-arrow-left"
                                                        ></em
                                                    ></a>
                                                    <input
                                                        type="text"
                                                        class="form-control border-transparent form-focus-none"
                                                        placeholder="Search files, folders"
                                                    />
                                                    <button
                                                        class="search-submit btn btn-icon"
                                                    >
                                                        <em
                                                            class="icon ni ni-search"
                                                        ></em>
                                                    </button>
                                                </div>
                                            </div>
                                            <!-- .search-wrap -->
                                        </div>
                                    </div>
                                    <div class="nk-fmg-listing nk-block-lg">
                                        <div class="nk-block-head-xs">
                                            <div class="nk-block-between g-2">
                                                <div class="nk-block-head-content">
                                                    <h6 class="nk-block-title title">Browse Files</h6>
                                                </div>
                                                <div class="nk-block-head-content">
                                                    <ul class="nk-block-tools g-3 nav">
                                                        <li><a data-bs-toggle="tab" href="#file-grid-view" class="nk-switch-icon active"><em class="icon ni ni-view-grid3-wd"></em></a></li>
                                                        <li><a data-bs-toggle="tab" href="#file-list-view" class="nk-switch-icon"><em class="icon ni ni-view-row-wd"></em></a></li>
                                                    </ul>
                                                </div>
                                            </div>
                                        </div><!-- .nk
                                        <!-- .nk-block-head -->
                                        <div class="tab-content">
                                            <div
                                                class="tab-pane active"
                                                id="file-grid-view"
                                            >
                                                <div
                                                    class="nk-files nk-files-view-grid"
                                                >

                                                    <div class="nk-files-head">
                                                      <div class="nk-file-item">
                                                        <div class="nk-file-info">
                                                          <div
                                                            v-for="(part, idx) in pathParts"
                                                            :key="idx"
                                                            class="dropdown"
                                                          >
                                                            <div
                                                              class="tb-head dropdown-toggle dropdown-indicator-folder-path"
                                                              data-bs-toggle="dropdown" @click="goToPath(idx)"
                                                            >
                                                              {{ part }}
                                                            </div>
                                                          </div>
                                                        </div>
                                                      </div>
                                                    </div>

                                                    <div
                                                        class="nk-files-list"
                                                    >
                                                        <BucketGridComponent
                                                            v-for="bucket in buckets"
                                                            :key="bucket.id"
                                                            :bucket="bucket"
                                                        />
                                                    </div>
                                                </div>
                                                <!-- .nk-files -->
                                            </div>
                                            <div class="tab-pane" id="file-list-view">
                                                <div class="nk-files nk-files-view-list">
                                                    <div class="nk-files-head">
                                                        <div class="nk-file-item">
                                                            <div class="nk-file-info">
                                                                <div class="tb-head dropdown-toggle dropdown-indicator-caret" data-bs-toggle="dropdown">Name</div>
                                                                <div class="dropdown-menu dropdown-menu-xs">
                                                                    <ul class="link-list-opt no-bdr">
                                                                        <li class="opt-head"><span>ORDER BY</span></li>
                                                                        <li><a href="#"><span>Descending</span></a></li>
                                                                        <li><a href="#"><span>Ascending</span></a></li>
                                                                    </ul>
                                                                </div>
                                                                <div class="tb-head"></div>
                                                            </div>
                                                            <div class="nk-file-meta">
                                                                <div class="dropdown">
                                                                    <div class="tb-head dropdown-toggle dropdown-indicator-down" data-bs-toggle="dropdown">Last Opened</div>
                                                                    <div class="dropdown-menu dropdown-menu-xs">
                                                                        <ul class="link-list-opt ui-colored no-bdr">
                                                                            <li class="opt-head"><span>ORDER BY</span></li>
                                                                            <li><a class="active" href="#"><span>Descending</span></a></li>
                                                                            <li><a href="#"><span>Ascending</span></a></li>
                                                                            <li class="divider"></li>
                                                                            <li class="opt-head"><span>SHOW</span></li>
                                                                            <li><a class="active" href="#"><span>Last Opened</span></a></li>
                                                                            <li><a href="#"><span>Name</span></a></li>
                                                                            <li><a href="#"><span>Size</span></a></li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </div>
                                                            <div class="nk-file-members">
                                                                <div class="tb-head">Members</div>
                                                            </div>
                                                            <div class="nk-file-actions">
                                                                <div class="dropdown">
                                                                    <a href="" class="dropdown-toggle btn btn-sm btn-icon btn-trigger" data-bs-toggle="dropdown"><em class="icon ni ni-more-h"></em></a>
                                                                    <div class="dropdown-menu dropdown-menu-end">
                                                                        <ul class="link-list-opt no-bdr">
                                                                            <li><a href="#file-share" data-bs-toggle="modal"><em class="icon ni ni-share"></em><span>Share</span></a></li>
                                                                            <li><a href="#file-copy" data-bs-toggle="modal"><em class="icon ni ni-copy"></em><span>Copy</span></a></li>
                                                                            <li><a href="#file-move" data-bs-toggle="modal"><em class="icon ni ni-forward-arrow"></em><span>Move</span></a></li>
                                                                            <li><a href="#" class="file-dl-toast"><em class="icon ni ni-download"></em><span>Download</span></a></li>
                                                                            <li><a href="#"><em class="icon ni ni-trash"></em><span>Delete</span></a></li>
                                                                        </ul>
                                                                    </div>
                                                                </div>
                                                            </div>
                                                        </div>
                                                    </div><!-- .nk-files-head -->
                                                    <div class="nk-files-list">
                                                        <BucketListComponent
                                                            v-for="bucket in buckets"
                                                            :key="bucket.id"
                                                            :bucket="bucket"
                                                        />
                                                    </div>

                                                </div><!-- .nk-files -->
                                            </div><!-- .
                                            <!-- .tab-pane -->
                                        </div>
                                        <!-- .tab-content -->
                                    </div>
                                    <!-- .nk-block -->
                                </div>
                                <!-- .nk-fmg-body-content -->
                            </div>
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
    <!-- .modal -->
    <!-- @@ Share File Modal @e -->
    <div class="modal fade" tabindex="-1" role="dialog" id="file-share">
        <div class="modal-dialog modal-md" role="document">
            <div class="modal-content">
                <div class="modal-header align-center">
                    <div class="nk-file-title">
                        <div class="nk-file-icon">
                            <span class="nk-file-icon-type">
                                <svg
                                    xmlns="http://www.w3.org/2000/svg"
                                    x="0px"
                                    y="0px"
                                    viewBox="0 0 72 72"
                                >
                                    <path
                                        fill="#6C87FE"
                                        d="M57.5,31h-23c-1.4,0-2.5-1.1-2.5-2.5v-10c0-1.4,1.1-2.5,2.5-2.5h23c1.4,0,2.5,1.1,2.5,2.5v10
	C60,29.9,58.9,31,57.5,31z"
                                    />
                                    <path
                                        fill="#8AA3FF"
                                        d="M59.8,61H12.2C8.8,61,6,58,6,54.4V17.6C6,14,8.8,11,12.2,11h18.5c1.7,0,3.3,1,4.1,2.6L38,24h21.8
	c3.4,0,6.2,2.4,6.2,6v24.4C66,58,63.2,61,59.8,61z"
                                    />
                                    <path
                                        display="none"
                                        fill="#8AA3FF"
                                        d="M62.1,61H9.9C7.8,61,6,59.2,6,57c0,0,0-31.5,0-42c0-2.2,1.8-4,3.9-4h19.3
	c1.6,0,3.2,0.2,3.9,2.3l2.7,6.8c0.5,1.1,1.6,1.9,2.8,1.9h23.5c2.2,0,3.9,1.8,3.9,4v31C66,59.2,64.2,61,62.1,61z"
                                    />
                                    <path
                                        fill="#798BFF"
                                        d="M7.7,59c2.2,2.4,4.7,2,6.3,2h45c1.1,0,3.2,0.1,5.3-2H7.7z"
                                    />
                                </svg>
                            </span>
                        </div>
                        <div class="nk-file-name">
                            <div class="nk-file-name-text">
                                <span class="title">UI/UX Design</span>
                            </div>
                            <div class="nk-file-name-sub">394.87 MB</div>
                        </div>
                    </div>
                    <a href="#" class="close" data-bs-dismiss="modal"
                        ><em class="icon ni ni-cross-sm"></em
                    ></a>
                </div>
                <div class="modal-body p-0">
                    <div class="nk-file-share-header">
                        <div class="nk-file-share-group">
                            <div class="nk-file-share-input-group">
                                <div
                                    class="nk-file-share-input nk-file-share-input-to"
                                >
                                    <label class="label">To</label>
                                    <input
                                        type="text"
                                        class="input-mail tagify"
                                        placeholder="Email or Name"
                                        data-whitelist="team@softnio.com, help@softnio.com, contact@softnio.com"
                                    />
                                </div>
                            </div>
                            <ul class="nk-file-share-nav">
                                <li>
                                    <span class="badge badge-sm bg-outline-gray"
                                        >Can View</span
                                    >
                                </li>
                            </ul>
                        </div>
                    </div>
                    <div class="nk-file-share-editor">
                        <div class="nk-file-share-field">
                            <textarea
                                class="form-control form-control-simple no-resize ex-large"
                                placeholder="Add a Message (optional)"
                            ></textarea>
                        </div>
                    </div>
                    <!-- .nk-file-share-editor -->
                </div>
                <!-- .modal-body -->
                <div class="modal-footer bg-light">
                    <ul class="btn-toolbar g-3">
                        <li>
                            <a
                                href="#"
                                data-bs-dismiss="modal"
                                class="btn btn-outline-light btn-white"
                                >Cancel</a
                            >
                        </li>
                        <li>
                            <a href="#" class="btn btn-primary">Share</a>
                        </li>
                    </ul>
                </div>
                <!-- .modal-footer -->
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modla-dialog -->
    </div>
    <!-- .modal -->
    <!-- @@ Copy File Modal @e -->
    <div class="modal fade" tabindex="-1" role="dialog" id="file-copy">
        <div class="modal-dialog modal-md" role="document">
            <div class="modal-content">
                <div class="modal-header align-center border-bottom-0">
                    <h5 class="modal-title">Copy item to...</h5>
                    <a href="#" class="close" data-bs-dismiss="modal"
                        ><em class="icon ni ni-cross-sm"></em
                    ></a>
                </div>
                <div class="modal-body pt-0 mt-n2">
                    <ul
                        class="breadcrumb breadcrumb-alt breadcrumb-xs breadcrumb-arrow mb-1"
                    >
                        <li class="breadcrumb-item">Project</li>
                        <li class="breadcrumb-item">Apps</li>
                    </ul>
                    <div class="nk-fmg-listing is-scrollable">
                        <div class="nk-files nk-files-view-list is-compact">
                            <div class="nk-files-list">
                                <div class="nk-file-item nk-file">
                                    <div class="nk-file-info">
                                        <a class="nk-file-link" href="#">
                                            <div class="nk-file-title">
                                                <div class="nk-file-icon">
                                                    <svg
                                                        xmlns="http://www.w3.org/2000/svg"
                                                        x="0px"
                                                        y="0px"
                                                        viewBox="0 0 72 72"
                                                    >
                                                        <path
                                                            fill="#6C87FE"
                                                            d="M57.5,31h-23c-1.4,0-2.5-1.1-2.5-2.5v-10c0-1.4,1.1-2.5,2.5-2.5h23c1.4,0,2.5,1.1,2.5,2.5v10
	C60,29.9,58.9,31,57.5,31z"
                                                        />
                                                        <path
                                                            fill="#8AA3FF"
                                                            d="M59.8,61H12.2C8.8,61,6,58,6,54.4V17.6C6,14,8.8,11,12.2,11h18.5c1.7,0,3.3,1,4.1,2.6L38,24h21.8
	c3.4,0,6.2,2.4,6.2,6v24.4C66,58,63.2,61,59.8,61z"
                                                        />
                                                        <path
                                                            display="none"
                                                            fill="#8AA3FF"
                                                            d="M62.1,61H9.9C7.8,61,6,59.2,6,57c0,0,0-31.5,0-42c0-2.2,1.8-4,3.9-4h19.3
	c1.6,0,3.2,0.2,3.9,2.3l2.7,6.8c0.5,1.1,1.6,1.9,2.8,1.9h23.5c2.2,0,3.9,1.8,3.9,4v31C66,59.2,64.2,61,62.1,61z"
                                                        />
                                                        <path
                                                            fill="#798BFF"
                                                            d="M7.7,59c2.2,2.4,4.7,2,6.3,2h45c1.1,0,3.2,0.1,5.3-2H7.7z"
                                                        />
                                                    </svg>
                                                </div>
                                                <div class="nk-file-name">
                                                    <div
                                                        class="nk-file-name-text"
                                                    >
                                                        <span class="title"
                                                            >UI/UX Design</span
                                                        >
                                                    </div>
                                                </div>
                                            </div>
                                        </a>
                                    </div>
                                    <div class="nk-file-actions">
                                        <a
                                            href="#"
                                            class="btn btn-sm btn-icon btn-trigger"
                                            ><em
                                                class="icon ni ni-chevron-right"
                                            ></em
                                        ></a>
                                    </div>
                                </div>
                                <!-- .nk-file -->
                                <div class="nk-file-item nk-file selected">
                                    <div class="nk-file-info">
                                        <a class="nk-file-link" href="#">
                                            <div class="nk-file-title">
                                                <div class="nk-file-icon">
                                                    <svg
                                                        xmlns="http://www.w3.org/2000/svg"
                                                        x="0px"
                                                        y="0px"
                                                        viewBox="0 0 72 72"
                                                    >
                                                        <path
                                                            fill="#6C87FE"
                                                            d="M57.5,31h-23c-1.4,0-2.5-1.1-2.5-2.5v-10c0-1.4,1.1-2.5,2.5-2.5h23c1.4,0,2.5,1.1,2.5,2.5v10
	C60,29.9,58.9,31,57.5,31z"
                                                        />
                                                        <path
                                                            fill="#8AA3FF"
                                                            d="M59.8,61H12.2C8.8,61,6,58,6,54.4V17.6C6,14,8.8,11,12.2,11h18.5c1.7,0,3.3,1,4.1,2.6L38,24h21.8
	c3.4,0,6.2,2.4,6.2,6v24.4C66,58,63.2,61,59.8,61z"
                                                        />
                                                        <path
                                                            display="none"
                                                            fill="#8AA3FF"
                                                            d="M62.1,61H9.9C7.8,61,6,59.2,6,57c0,0,0-31.5,0-42c0-2.2,1.8-4,3.9-4h19.3
	c1.6,0,3.2,0.2,3.9,2.3l2.7,6.8c0.5,1.1,1.6,1.9,2.8,1.9h23.5c2.2,0,3.9,1.8,3.9,4v31C66,59.2,64.2,61,62.1,61z"
                                                        />
                                                        <path
                                                            fill="#798BFF"
                                                            d="M7.7,59c2.2,2.4,4.7,2,6.3,2h45c1.1,0,3.2,0.1,5.3-2H7.7z"
                                                        />
                                                    </svg>
                                                </div>
                                                <div class="nk-file-name">
                                                    <div
                                                        class="nk-file-name-text"
                                                    >
                                                        <span class="title"
                                                            >UI Design</span
                                                        >
                                                    </div>
                                                </div>
                                            </div>
                                        </a>
                                    </div>
                                    <div class="nk-file-actions">
                                        <a
                                            href="#"
                                            class="btn btn-sm btn-icon btn-trigger"
                                            ><em
                                                class="icon ni ni-chevron-right"
                                            ></em
                                        ></a>
                                    </div>
                                </div>
                                <!-- .nk-file -->
                                <div class="nk-file-item nk-file">
                                    <div class="nk-file-info">
                                        <a class="nk-file-link" href="#">
                                            <div class="nk-file-title">
                                                <div class="nk-file-icon">
                                                    <svg
                                                        xmlns="http://www.w3.org/2000/svg"
                                                        viewBox="0 0 72 72"
                                                    >
                                                        <g>
                                                            <rect
                                                                x="32"
                                                                y="16"
                                                                width="28"
                                                                height="15"
                                                                rx="2.5"
                                                                ry="2.5"
                                                                style="
                                                                    fill: #6c87fe;
                                                                "
                                                            />
                                                            <path
                                                                d="M59.7778,61H12.2222A6.4215,6.4215,0,0,1,6,54.3962V17.6038A6.4215,6.4215,0,0,1,12.2222,11H30.6977a4.6714,4.6714,0,0,1,4.1128,2.5644L38,24H59.7778A5.91,5.91,0,0,1,66,30V54.3962A6.4215,6.4215,0,0,1,59.7778,61Z"
                                                                style="
                                                                    fill: #8aa3ff;
                                                                "
                                                            />
                                                            <path
                                                                d="M7.7454,58.9807C9.9352,61.3864,12.4882,61.0163,14,61H59a6.3373,6.3373,0,0,0,5.2562-2.0193Z"
                                                                style="
                                                                    fill: #798bff;
                                                                "
                                                            />
                                                            <path
                                                                d="M29.6309,37.36a3.0236,3.0236,0,0,1-.86-2.39A4.3748,4.3748,0,0,1,32.9961,31h.0078a4.36,4.36,0,0,1,4.22,3.9121,3.0532,3.0532,0,0,1-.8545,2.4482A4.4158,4.4158,0,0,1,33.23,38.53c-.0771,0-.1533-.002-.23-.0049A4.519,4.519,0,0,1,29.6309,37.36Zm13.8359,2.7549a1,1,0,1,0-.9336,1.77c.7207.38,1.4658,2.126,1.4668,4.39V48a1,1,0,0,0,2,0V46.2744C45.999,43.3447,45.0049,40.9268,43.4668,40.1152ZM40.165,37.3965c-.1445.084-.29.168-.4316.2549a1,1,0,0,0,.5215,1.8535.9887.9887,0,0,0,.52-.1465c.1289-.0781.2607-.1543.3916-.23a4.2311,4.2311,0,0,0,2.1465-2.124.9839.9839,0,0,0,.0313-.1045A3.8411,3.8411,0,0,0,40.5,32.5352a1,1,0,0,0-.4922,1.9395,1.8773,1.8773,0,0,1,1.4,1.9092A2.835,2.835,0,0,1,40.165,37.3965ZM36.5,41h-7c-2.5234,0-4.5,2.7822-4.5,6.333V48.5a.8355.8355,0,0,0,.0588.2914.9731.9731,0,0,0,.3508.4946C26.4646,50.2812,29.4614,51,33,51s6.5353-.7187,7.59-1.7139a.9726.9726,0,0,0,.3509-.4949A.8361.8361,0,0,0,41,48.5V47.333C41,43.7822,39.0234,41,36.5,41Z"
                                                                style="
                                                                    fill: #4b66bc;
                                                                "
                                                            />
                                                        </g>
                                                    </svg>
                                                </div>
                                                <div class="nk-file-name">
                                                    <div
                                                        class="nk-file-name-text"
                                                    >
                                                        <span class="title"
                                                            >Projects</span
                                                        >
                                                    </div>
                                                </div>
                                            </div>
                                        </a>
                                    </div>
                                    <div class="nk-file-actions">
                                        <a
                                            href="#"
                                            class="btn btn-sm btn-icon btn-trigger"
                                            ><em
                                                class="icon ni ni-chevron-right"
                                            ></em
                                        ></a>
                                    </div>
                                </div>
                                <!-- .nk-file -->
                                <div class="nk-file-item nk-file">
                                    <div class="nk-file-info">
                                        <a class="nk-file-link" href="#">
                                            <div class="nk-file-title">
                                                <div class="nk-file-icon">
                                                    <svg
                                                        xmlns="http://www.w3.org/2000/svg"
                                                        x="0px"
                                                        y="0px"
                                                        viewBox="0 0 72 72"
                                                    >
                                                        <path
                                                            fill="#6C87FE"
                                                            d="M57.5,31h-23c-1.4,0-2.5-1.1-2.5-2.5v-10c0-1.4,1.1-2.5,2.5-2.5h23c1.4,0,2.5,1.1,2.5,2.5v10
	C60,29.9,58.9,31,57.5,31z"
                                                        />
                                                        <path
                                                            fill="#8AA3FF"
                                                            d="M59.8,61H12.2C8.8,61,6,58,6,54.4V17.6C6,14,8.8,11,12.2,11h18.5c1.7,0,3.3,1,4.1,2.6L38,24h21.8
	c3.4,0,6.2,2.4,6.2,6v24.4C66,58,63.2,61,59.8,61z"
                                                        />
                                                        <path
                                                            display="none"
                                                            fill="#8AA3FF"
                                                            d="M62.1,61H9.9C7.8,61,6,59.2,6,57c0,0,0-31.5,0-42c0-2.2,1.8-4,3.9-4h19.3
	c1.6,0,3.2,0.2,3.9,2.3l2.7,6.8c0.5,1.1,1.6,1.9,2.8,1.9h23.5c2.2,0,3.9,1.8,3.9,4v31C66,59.2,64.2,61,62.1,61z"
                                                        />
                                                        <path
                                                            fill="#798BFF"
                                                            d="M7.7,59c2.2,2.4,4.7,2,6.3,2h45c1.1,0,3.2,0.1,5.3-2H7.7z"
                                                        />
                                                    </svg>
                                                </div>
                                                <div class="nk-file-name">
                                                    <div
                                                        class="nk-file-name-text"
                                                    >
                                                        <span class="title"
                                                            >2019 Project</span
                                                        >
                                                    </div>
                                                </div>
                                            </div>
                                        </a>
                                    </div>
                                    <div class="nk-file-actions">
                                        <a
                                            href="#"
                                            class="btn btn-sm btn-icon btn-trigger"
                                            ><em
                                                class="icon ni ni-chevron-right"
                                            ></em
                                        ></a>
                                    </div>
                                </div>
                                <!-- .nk-file -->
                            </div>
                        </div>
                    </div>
                </div>
                <!-- .modal-body -->
                <div class="modal-footer modal-footer-stretch bg-light">
                    <div class="modal-footer-between">
                        <div class="g">
                            <a href="#" class="link link-primary"
                                >Create New Folder</a
                            >
                        </div>
                        <div class="g">
                            <ul class="btn-toolbar g-3">
                                <li>
                                    <a
                                        href="#"
                                        data-bs-dismiss="modal"
                                        class="btn btn-outline-light btn-white"
                                        >Cancel</a
                                    >
                                </li>
                                <li>
                                    <a href="#" class="btn btn-primary">Copy</a>
                                </li>
                            </ul>
                        </div>
                    </div>
                </div>
                <!-- .modal-footer -->
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modla-dialog -->
    </div>
    <!-- .modal -->
    <!-- @@ Move File Modal @e -->
    <div class="modal fade" tabindex="-1" role="dialog" id="file-move">
        <div class="modal-dialog modal-md" role="document">
            <div class="modal-content">
                <div class="modal-header align-center border-bottom-0">
                    <h5 class="modal-title">Move item to...</h5>
                    <a href="#" class="close" data-bs-dismiss="modal"
                        ><em class="icon ni ni-cross-sm"></em
                    ></a>
                </div>
                <div class="modal-body pt-0 mt-n2">
                    <ul
                        class="breadcrumb breadcrumb-alt breadcrumb-xs breadcrumb-arrow mb-1"
                    >
                        <li class="breadcrumb-item">Project</li>
                        <li class="breadcrumb-item">Apps</li>
                    </ul>
                    <div class="nk-fmg-listing is-scrollable">
                        <div class="nk-files nk-files-view-list is-compact">
                            <div class="nk-files-list">
                                <div class="nk-file-item nk-file">
                                    <div class="nk-file-info">
                                        <a class="nk-file-link" href="#">
                                            <div class="nk-file-title">
                                                <div class="nk-file-icon">
                                                    <svg
                                                        xmlns="http://www.w3.org/2000/svg"
                                                        x="0px"
                                                        y="0px"
                                                        viewBox="0 0 72 72"
                                                    >
                                                        <path
                                                            fill="#6C87FE"
                                                            d="M57.5,31h-23c-1.4,0-2.5-1.1-2.5-2.5v-10c0-1.4,1.1-2.5,2.5-2.5h23c1.4,0,2.5,1.1,2.5,2.5v10
	C60,29.9,58.9,31,57.5,31z"
                                                        />
                                                        <path
                                                            fill="#8AA3FF"
                                                            d="M59.8,61H12.2C8.8,61,6,58,6,54.4V17.6C6,14,8.8,11,12.2,11h18.5c1.7,0,3.3,1,4.1,2.6L38,24h21.8
	c3.4,0,6.2,2.4,6.2,6v24.4C66,58,63.2,61,59.8,61z"
                                                        />
                                                        <path
                                                            display="none"
                                                            fill="#8AA3FF"
                                                            d="M62.1,61H9.9C7.8,61,6,59.2,6,57c0,0,0-31.5,0-42c0-2.2,1.8-4,3.9-4h19.3
	c1.6,0,3.2,0.2,3.9,2.3l2.7,6.8c0.5,1.1,1.6,1.9,2.8,1.9h23.5c2.2,0,3.9,1.8,3.9,4v31C66,59.2,64.2,61,62.1,61z"
                                                        />
                                                        <path
                                                            fill="#798BFF"
                                                            d="M7.7,59c2.2,2.4,4.7,2,6.3,2h45c1.1,0,3.2,0.1,5.3-2H7.7z"
                                                        />
                                                    </svg>
                                                </div>
                                                <div class="nk-file-name">
                                                    <div
                                                        class="nk-file-name-text"
                                                    >
                                                        <span class="title"
                                                            >UI/UX Design</span
                                                        >
                                                    </div>
                                                </div>
                                            </div>
                                        </a>
                                    </div>
                                    <div class="nk-file-actions">
                                        <a
                                            href="#"
                                            class="btn btn-sm btn-icon btn-trigger"
                                            ><em
                                                class="icon ni ni-chevron-right"
                                            ></em
                                        ></a>
                                    </div>
                                </div>
                                <!-- .nk-file -->
                                <div class="nk-file-item nk-file">
                                    <div class="nk-file-info">
                                        <a class="nk-file-link" href="#">
                                            <div class="nk-file-title">
                                                <div class="nk-file-icon">
                                                    <svg
                                                        xmlns="http://www.w3.org/2000/svg"
                                                        x="0px"
                                                        y="0px"
                                                        viewBox="0 0 72 72"
                                                    >
                                                        <path
                                                            fill="#6C87FE"
                                                            d="M57.5,31h-23c-1.4,0-2.5-1.1-2.5-2.5v-10c0-1.4,1.1-2.5,2.5-2.5h23c1.4,0,2.5,1.1,2.5,2.5v10
	C60,29.9,58.9,31,57.5,31z"
                                                        />
                                                        <path
                                                            fill="#8AA3FF"
                                                            d="M59.8,61H12.2C8.8,61,6,58,6,54.4V17.6C6,14,8.8,11,12.2,11h18.5c1.7,0,3.3,1,4.1,2.6L38,24h21.8
	c3.4,0,6.2,2.4,6.2,6v24.4C66,58,63.2,61,59.8,61z"
                                                        />
                                                        <path
                                                            display="none"
                                                            fill="#8AA3FF"
                                                            d="M62.1,61H9.9C7.8,61,6,59.2,6,57c0,0,0-31.5,0-42c0-2.2,1.8-4,3.9-4h19.3
	c1.6,0,3.2,0.2,3.9,2.3l2.7,6.8c0.5,1.1,1.6,1.9,2.8,1.9h23.5c2.2,0,3.9,1.8,3.9,4v31C66,59.2,64.2,61,62.1,61z"
                                                        />
                                                        <path
                                                            fill="#798BFF"
                                                            d="M7.7,59c2.2,2.4,4.7,2,6.3,2h45c1.1,0,3.2,0.1,5.3-2H7.7z"
                                                        />
                                                    </svg>
                                                </div>
                                                <div class="nk-file-name">
                                                    <div
                                                        class="nk-file-name-text"
                                                    >
                                                        <span class="title"
                                                            >2019 Project</span
                                                        >
                                                    </div>
                                                </div>
                                            </div>
                                        </a>
                                    </div>
                                    <div class="nk-file-actions">
                                        <a
                                            href="#"
                                            class="btn btn-sm btn-icon btn-trigger"
                                            ><em
                                                class="icon ni ni-chevron-right"
                                            ></em
                                        ></a>
                                    </div>
                                </div>
                                <!-- .nk-file -->
                                <div class="nk-file-item nk-file selected">
                                    <div class="nk-file-info">
                                        <a class="nk-file-link" href="#">
                                            <div class="nk-file-title">
                                                <div class="nk-file-icon">
                                                    <svg
                                                        xmlns="http://www.w3.org/2000/svg"
                                                        viewBox="0 0 72 72"
                                                    >
                                                        <g>
                                                            <rect
                                                                x="32"
                                                                y="16"
                                                                width="28"
                                                                height="15"
                                                                rx="2.5"
                                                                ry="2.5"
                                                                style="
                                                                    fill: #6c87fe;
                                                                "
                                                            />
                                                            <path
                                                                d="M59.7778,61H12.2222A6.4215,6.4215,0,0,1,6,54.3962V17.6038A6.4215,6.4215,0,0,1,12.2222,11H30.6977a4.6714,4.6714,0,0,1,4.1128,2.5644L38,24H59.7778A5.91,5.91,0,0,1,66,30V54.3962A6.4215,6.4215,0,0,1,59.7778,61Z"
                                                                style="
                                                                    fill: #8aa3ff;
                                                                "
                                                            />
                                                            <path
                                                                d="M7.7454,58.9807C9.9352,61.3864,12.4882,61.0163,14,61H59a6.3373,6.3373,0,0,0,5.2562-2.0193Z"
                                                                style="
                                                                    fill: #798bff;
                                                                "
                                                            />
                                                            <path
                                                                d="M29.6309,37.36a3.0236,3.0236,0,0,1-.86-2.39A4.3748,4.3748,0,0,1,32.9961,31h.0078a4.36,4.36,0,0,1,4.22,3.9121,3.0532,3.0532,0,0,1-.8545,2.4482A4.4158,4.4158,0,0,1,33.23,38.53c-.0771,0-.1533-.002-.23-.0049A4.519,4.519,0,0,1,29.6309,37.36Zm13.8359,2.7549a1,1,0,1,0-.9336,1.77c.7207.38,1.4658,2.126,1.4668,4.39V48a1,1,0,0,0,2,0V46.2744C45.999,43.3447,45.0049,40.9268,43.4668,40.1152ZM40.165,37.3965c-.1445.084-.29.168-.4316.2549a1,1,0,0,0,.5215,1.8535.9887.9887,0,0,0,.52-.1465c.1289-.0781.2607-.1543.3916-.23a4.2311,4.2311,0,0,0,2.1465-2.124.9839.9839,0,0,0,.0313-.1045A3.8411,3.8411,0,0,0,40.5,32.5352a1,1,0,0,0-.4922,1.9395,1.8773,1.8773,0,0,1,1.4,1.9092A2.835,2.835,0,0,1,40.165,37.3965ZM36.5,41h-7c-2.5234,0-4.5,2.7822-4.5,6.333V48.5a.8355.8355,0,0,0,.0588.2914.9731.9731,0,0,0,.3508.4946C26.4646,50.2812,29.4614,51,33,51s6.5353-.7187,7.59-1.7139a.9726.9726,0,0,0,.3509-.4949A.8361.8361,0,0,0,41,48.5V47.333C41,43.7822,39.0234,41,36.5,41Z"
                                                                style="
                                                                    fill: #4b66bc;
                                                                "
                                                            />
                                                        </g>
                                                    </svg>
                                                </div>
                                                <div class="nk-file-name">
                                                    <div
                                                        class="nk-file-name-text"
                                                    >
                                                        <span class="title"
                                                            >Projects</span
                                                        >
                                                    </div>
                                                </div>
                                            </div>
                                        </a>
                                    </div>
                                    <div class="nk-file-actions">
                                        <a
                                            href="#"
                                            class="btn btn-sm btn-icon btn-trigger"
                                            ><em
                                                class="icon ni ni-chevron-right"
                                            ></em
                                        ></a>
                                    </div>
                                </div>
                                <!-- .nk-file -->
                                <div class="nk-file-item nk-file">
                                    <div class="nk-file-info">
                                        <a class="nk-file-link" href="#">
                                            <div class="nk-file-title">
                                                <div class="nk-file-icon">
                                                    <svg
                                                        xmlns="http://www.w3.org/2000/svg"
                                                        x="0px"
                                                        y="0px"
                                                        viewBox="0 0 72 72"
                                                    >
                                                        <path
                                                            fill="#6C87FE"
                                                            d="M57.5,31h-23c-1.4,0-2.5-1.1-2.5-2.5v-10c0-1.4,1.1-2.5,2.5-2.5h23c1.4,0,2.5,1.1,2.5,2.5v10
	C60,29.9,58.9,31,57.5,31z"
                                                        />
                                                        <path
                                                            fill="#8AA3FF"
                                                            d="M59.8,61H12.2C8.8,61,6,58,6,54.4V17.6C6,14,8.8,11,12.2,11h18.5c1.7,0,3.3,1,4.1,2.6L38,24h21.8
	c3.4,0,6.2,2.4,6.2,6v24.4C66,58,63.2,61,59.8,61z"
                                                        />
                                                        <path
                                                            display="none"
                                                            fill="#8AA3FF"
                                                            d="M62.1,61H9.9C7.8,61,6,59.2,6,57c0,0,0-31.5,0-42c0-2.2,1.8-4,3.9-4h19.3
	c1.6,0,3.2,0.2,3.9,2.3l2.7,6.8c0.5,1.1,1.6,1.9,2.8,1.9h23.5c2.2,0,3.9,1.8,3.9,4v31C66,59.2,64.2,61,62.1,61z"
                                                        />
                                                        <path
                                                            fill="#798BFF"
                                                            d="M7.7,59c2.2,2.4,4.7,2,6.3,2h45c1.1,0,3.2,0.1,5.3-2H7.7z"
                                                        />
                                                    </svg>
                                                </div>
                                                <div class="nk-file-name">
                                                    <div
                                                        class="nk-file-name-text"
                                                    >
                                                        <span class="title"
                                                            >UI Design</span
                                                        >
                                                    </div>
                                                </div>
                                            </div>
                                        </a>
                                    </div>
                                    <div class="nk-file-actions">
                                        <a
                                            href="#"
                                            class="btn btn-sm btn-icon btn-trigger"
                                            ><em
                                                class="icon ni ni-chevron-right"
                                            ></em
                                        ></a>
                                    </div>
                                </div>
                                <!-- .nk-file -->
                            </div>
                        </div>
                    </div>
                </div>
                <!-- .modal-body -->
                <div class="modal-footer modal-footer-stretch bg-light">
                    <div class="modal-footer-between">
                        <div class="g">
                            <a href="#" class="link link-primary"
                                >Create New Folder</a
                            >
                        </div>
                        <div class="g">
                            <ul class="btn-toolbar g-3">
                                <li>
                                    <a
                                        href="#"
                                        data-bs-dismiss="modal"
                                        class="btn btn-outline-light btn-white"
                                        >Cancel</a
                                    >
                                </li>
                                <li>
                                    <a href="#" class="btn btn-primary">Move</a>
                                </li>
                            </ul>
                        </div>
                    </div>
                </div>
                <!-- .modal-footer -->
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modla-dialog -->
    </div>
    <!-- .modal -->
    <!-- @@ File Details Modal @e -->
    <div class="modal fade" tabindex="-1" role="dialog" id="file-details">
        <div class="modal-dialog modal-md" role="document">
            <div class="modal-content">
                <div class="modal-header align-center">
                    <div class="nk-file-title">
                        <div class="nk-file-icon">
                            <span class="nk-file-icon-type">
                                <svg
                                    xmlns="http://www.w3.org/2000/svg"
                                    x="0px"
                                    y="0px"
                                    viewBox="0 0 72 72"
                                >
                                    <path
                                        fill="#6C87FE"
                                        d="M57.5,31h-23c-1.4,0-2.5-1.1-2.5-2.5v-10c0-1.4,1.1-2.5,2.5-2.5h23c1.4,0,2.5,1.1,2.5,2.5v10
	C60,29.9,58.9,31,57.5,31z"
                                    />
                                    <path
                                        fill="#8AA3FF"
                                        d="M59.8,61H12.2C8.8,61,6,58,6,54.4V17.6C6,14,8.8,11,12.2,11h18.5c1.7,0,3.3,1,4.1,2.6L38,24h21.8
	c3.4,0,6.2,2.4,6.2,6v24.4C66,58,63.2,61,59.8,61z"
                                    />
                                    <path
                                        display="none"
                                        fill="#8AA3FF"
                                        d="M62.1,61H9.9C7.8,61,6,59.2,6,57c0,0,0-31.5,0-42c0-2.2,1.8-4,3.9-4h19.3
	c1.6,0,3.2,0.2,3.9,2.3l2.7,6.8c0.5,1.1,1.6,1.9,2.8,1.9h23.5c2.2,0,3.9,1.8,3.9,4v31C66,59.2,64.2,61,62.1,61z"
                                    />
                                    <path
                                        fill="#798BFF"
                                        d="M7.7,59c2.2,2.4,4.7,2,6.3,2h45c1.1,0,3.2,0.1,5.3-2H7.7z"
                                    />
                                </svg>
                            </span>
                        </div>
                        <div class="nk-file-name">
                            <div class="nk-file-name-text">
                                <span class="title">UI/UX Design</span>
                            </div>
                            <div class="nk-file-name-sub">Project</div>
                        </div>
                    </div>
                    <a href="#" class="close" data-bs-dismiss="modal"
                        ><em class="icon ni ni-cross-sm"></em
                    ></a>
                </div>
                <div class="modal-body">
                    <div class="nk-file-details">
                        <div class="nk-file-details-row">
                            <div class="nk-file-details-col">Type</div>
                            <div class="nk-file-details-col">Folder</div>
                        </div>
                        <div class="nk-file-details-row">
                            <div class="nk-file-details-col">Size</div>
                            <div class="nk-file-details-col">35.48 MB</div>
                        </div>
                        <div class="nk-file-details-row">
                            <div class="nk-file-details-col">Location</div>
                            <div class="nk-file-details-col">
                                <ul
                                    class="breadcrumb breadcrumb-sm breadcrumb-alt breadcrumb-arrow"
                                >
                                    <li class="breadcrumb-item">ThemeForest</li>
                                    <li class="breadcrumb-item">Project</li>
                                </ul>
                            </div>
                        </div>
                        <div class="nk-file-details-row">
                            <div class="nk-file-details-col">Owner</div>
                            <div class="nk-file-details-col">Me</div>
                        </div>
                        <div class="nk-file-details-row">
                            <div class="nk-file-details-col">Shared with</div>
                            <div class="nk-file-details-col">
                                <div class="user-avatar-group">
                                    <div class="user-avatar xs">
                                        <img
                                            src="/images/avatar/b-sm.jpg"
                                            alt=""
                                        />
                                    </div>
                                    <div class="user-avatar xs bg-purple">
                                        <span>IH</span>
                                    </div>
                                    <div class="user-avatar xs bg-pink">
                                        <span>AB</span>
                                    </div>
                                    <div class="user-avatar xs bg-light">
                                        <span>+2</span>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="nk-file-details-row">
                            <div class="nk-file-details-col">Modified</div>
                            <div class="nk-file-details-col">
                                Feb 19, 2020 by Abu Bit Istiyak
                            </div>
                        </div>
                        <div class="nk-file-details-row">
                            <div class="nk-file-details-col">Opened</div>
                            <div class="nk-file-details-col">
                                Apr 23, 2020 by Me
                            </div>
                        </div>
                        <div class="nk-file-details-row">
                            <div class="nk-file-details-col">Created</div>
                            <div class="nk-file-details-col">Feb 19, 2020</div>
                        </div>
                    </div>
                </div>
                <!-- .modal-body -->
                <div class="modal-footer modal-footer-stretch bg-light">
                    <div class="modal-footer-between">
                        <div class="g">
                            <a href="#" class="link link-primary"
                                >View All Activity</a
                            >
                        </div>
                        <div class="g">
                            <ul class="btn-toolbar g-3">
                                <li>
                                    <a
                                        href="#file-share"
                                        data-bs-toggle="modal"
                                        data-bs-dismiss="modal"
                                        class="btn btn-outline-light btn-white"
                                        >Share</a
                                    >
                                </li>
                                <li>
                                    <a
                                        href="#"
                                        class="btn btn-primary file-dl-toast"
                                        >Download</a
                                    >
                                </li>
                            </ul>
                        </div>
                    </div>
                </div>
                <!-- .modal-footer -->
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modla-dialog -->
    </div>
    <!-- .modal -->
    <!-- @@ File Upload Modal @e -->
    <div class="modal fade" tabindex="-1" role="dialog" id="file-upload">
        <div class="modal-dialog modal-md" role="document">
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-md">
                    <div class="nk-upload-form">
                        <h5 class="title mb-3">Upload File</h5>
                            <div v-if="uploading">
                                <div class="spinner-border spinner-border-sm text-primary" role="status">
                                    <span class="visually-hidden">Loading...</span>
                                </div>
                                <span>
                                    <em class="icon ni"></em>
                                    <span class="text">Please wait while we process your files. Do not close or refresh.</span>
                                </span>
                            </div>
                        <div
                            ref="dropzoneRef"
                            class="upload-zone small bg-lighter"
                        >
                            <div class="dz-message" data-dz-message>
                                <span class="dz-message-text"
                                    ><span>Drag and drop</span> file here or
                                    <span>browse</span></span
                                >
                            </div>
                        </div>
                    </div>
                    <!--
                    <div class="nk-upload-list">
                        <h6 class="title">Uploaded Files</h6>
                        <div class="nk-upload-item">
                            <div class="nk-upload-icon">
                                <svg
                                    xmlns="http://www.w3.org/2000/svg"
                                    viewBox="0 0 72 72"
                                >
                                    <g>
                                        <rect
                                            x="16"
                                            y="14"
                                            width="40"
                                            height="44"
                                            rx="6"
                                            ry="6"
                                            style="fill: #7e95c4"
                                        />
                                        <rect
                                            x="32"
                                            y="17"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="32"
                                            y="22"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="32"
                                            y="27"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="32"
                                            y="32"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="32"
                                            y="37"
                                            width="8"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <path
                                            d="M35,14h2a0,0,0,0,1,0,0V43a1,1,0,0,1-1,1h0a1,1,0,0,1-1-1V14A0,0,0,0,1,35,14Z"
                                            style="fill: #fff"
                                        />
                                        <path
                                            d="M38.0024,42H33.9976A1.9976,1.9976,0,0,0,32,43.9976v2.0047A1.9976,1.9976,0,0,0,33.9976,48h4.0047A1.9976,1.9976,0,0,0,40,46.0024V43.9976A1.9976,1.9976,0,0,0,38.0024,42Zm-.0053,4H34V44h4Z"
                                            style="fill: #fff"
                                        />
                                    </g>
                                </svg>
                            </div>
                            <div class="nk-upload-info">
                                <div class="nk-upload-title">
                                    <span class="title"
                                        >dashlite-latest-version.zip</span
                                    >
                                </div>
                                <div class="nk-upload-size">25.49 MB</div>
                            </div>
                            <div class="nk-upload-action">
                                <a
                                    href="#"
                                    class="btn btn-icon btn-trigger"
                                    data-bs-dismiss="modal"
                                    ><em class="icon ni ni-trash"></em
                                ></a>
                            </div>
                        </div>
                        <div class="nk-upload-item">
                            <div class="nk-upload-icon">
                                <svg
                                    xmlns="http://www.w3.org/2000/svg"
                                    viewBox="0 0 72 72"
                                >
                                    <g>
                                        <path
                                            d="M50,61H22a6,6,0,0,1-6-6V22l9-11H50a6,6,0,0,1,6,6V55A6,6,0,0,1,50,61Z"
                                            style="fill: #599def"
                                        />
                                        <path
                                            d="M25,20.556A1.444,1.444,0,0,1,23.556,22H16l9-11h0Z"
                                            style="fill: #c2e1ff"
                                        />
                                        <rect
                                            x="27"
                                            y="31"
                                            width="18"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="27"
                                            y="36"
                                            width="18"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="27"
                                            y="41"
                                            width="18"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                        <rect
                                            x="27"
                                            y="46"
                                            width="12"
                                            height="2"
                                            rx="1"
                                            ry="1"
                                            style="fill: #fff"
                                        />
                                    </g>
                                </svg>
                            </div>
                            <div class="nk-upload-info">
                                <div class="nk-upload-title">
                                    <span class="title"
                                        >Update work history.docx</span
                                    >
                                    <span class="meta">70% Done</span>
                                </div>
                                <div class="nk-upload-progress">
                                    <div class="progress progress-sm">
                                        <div
                                            class="progress-bar"
                                            data-progress="70"
                                        ></div>
                                    </div>
                                </div>
                            </div>
                            <div class="nk-upload-action">
                                <a
                                    href="#"
                                    class="btn btn-icon btn-trigger"
                                    data-bs-dismiss="modal"
                                    ><em class="icon ni ni-trash"></em
                                ></a>
                            </div>
                        </div>
                    </div>-->
                    <div class="nk-modal-action justify-end">
                        <ul class="btn-toolbar g-4 align-center">
                            <li>
                                <a href="#" class="link link-primary">Cancel</a>
                            </li>
                            <li>
                                <button
                                    class="btn btn-primary"
                                    @click="handleValidateUpload"
                                    data-bs-dismiss="modal"
                                >
                                   Add Files
                                </button>
                            </li>
                        </ul>
                    </div>
                </div>
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modla-dialog -->
    </div>
    <!-- @@ Profile Edit Modal @e -->
    <div class="modal fade" role="dialog" id="profile-edit">
        <div
            class="modal-dialog modal-dialog-centered modal-sm"
            role="document"
        >
            <div class="modal-content">
                <a href="#" class="close" data-bs-dismiss="modal"
                    ><em class="icon ni ni-cross-sm"></em
                ></a>
                <div class="modal-body modal-body-lg">
                    <h5 class="title">New Folder</h5>
                    <!-- .nav-tabs -->
                    <div class="tab-content">
                        <form @submit.prevent="handleCreateFolderSubmit">
                            <div class="tab-pane active" id="personal">
                                <div class="row gy-4">
                                    <div class="col-md-12">
                                        <div class="form-group">
                                            <input
                                                type="text"
                                                class="form-control form-control-lg"
                                                id="folder-name"
                                                v-model="form.object_name"
                                                placeholder="Enter folder name"
                                            />
                                        </div>
                                    </div>
                                    <div class="col-12">
                                        <ul
                                            class="align-center flex-wrap flex-sm-nowrap gx-4 gy-2"
                                        >
                                            <li>
                                                <button
                                                    type="submit"
                                                    class="btn btn-lg btn-primary"
                                                    data-bs-dismiss="modal"
                                                >
                                                    Create
                                                </button>
                                            </li>
                                            <li>
                                                <a
                                                    href="#"
                                                    data-bs-dismiss="modal"
                                                    class="link link-light"
                                                    >Cancel</a
                                                >
                                            </li>
                                        </ul>
                                    </div>
                                </div>
                            </div>
                        </form>
                    </div>
                    <!-- .tab-content -->
                </div>
                <!-- .modal-body -->
            </div>
            <!-- .modal-content -->
        </div>
        <!-- .modal-dialog -->
    </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch, nextTick } from "vue";
import { useRoute } from "vue-router";
import { BucketService } from "../../shared/service/BucketService";
import BucketGridComponent from "./grid-view/BucketComponent.vue";
import BucketListComponent from "./list-view/BucketComponent.vue";
import MainMenu from "../../shared/components/MainMenu.vue";
import UserMenu from "../../shared/components/UserMenu.vue";

const route = useRoute();
const { createBucket, getBuckets } = BucketService();
var rootPath = route.query.path || "/";
const buckets = ref([]); // Holds the bucket list
const uploading = ref(false);
const pathParts = ref<string[]>([]);

watch(
    () => route.query.path,
    (newPath) => {
        if (newPath) {
            if (rootPath !== "/") {
                rootPath = rootPath + "/" + newPath;
            } else {
                rootPath = rootPath + newPath;
            }
            loadBuckets(rootPath);
            updatePathParts(rootPath);
        }
    },
    { immediate: true }
);

const form = ref({
    path: "/",
    object_name: "",
    object_size: "0",
    type: "D",
});

const loadBuckets = async (rootPath: string = "/") => {
    buckets.value = await getBuckets(rootPath);
};

function goToPath(idx: number) {
  const fullPath = "/" + pathParts.value.slice(0, idx + 1).join("/");
  loadBuckets(fullPath);
  updatePathParts(fullPath);
}

const handleCreateFolderSubmit = async () => {
    try {
        form.value.path = rootPath;
        const response = await createBucket(form.value);
        await loadBuckets(rootPath);
    } catch (err) {
        console.error("Failed to submit form:", err);
    }
};

const handleValidateUpload = async () => {
    try {
        await loadBuckets(rootPath);
    } catch (err) {
        console.error("Failed to validate upload:", err);
    }
};

// Dropzone bloc
onMounted(async () => {
  uploading.value = false;

    await nextTick();

    // Wait a tick to make sure DOM is rendered
    NioApp?.Dropzone?.init?.();
    // Get Dropzone instance on the .upload-zone
    const dz = Dropzone.forElement(".upload-zone");
    if (dz) {
        dz.on("success", (file, response) => {
          // Upload in progress, do not reload or close the page
          uploading.value = false;
        });

        dz.on("error", (file, error) => {
          // Error occured when uploading file
          uploading.value = false;
        });

        dz.on("sending", function (file, xhr, formData) {
            uploading.value = true;
            formData.append("path", rootPath);
            // Add Authorization header manually
            const token = localStorage.getItem("token");
            if (token) {
              xhr.setRequestHeader("Authorization", `Bearer ${token}`);
            }
        });
    } else {
        console.warn("Dropzone instance not found");
    }

    loadBuckets();
});

function updatePathParts(path: string) {
  // remove leading slash, split by "/"
  pathParts.value = path.split("/").filter(Boolean);
}

</script>

<style scoped></style>
