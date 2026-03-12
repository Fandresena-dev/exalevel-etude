<template>
  <div class="nk-content">
    <div class="container-fluid">
      <div class="nk-content-inner">
        <div class="nk-content-body">
          <!-- Page Head -->
          <div class="nk-block-head nk-block-head-sm">
            <div class="nk-block-between">
              <div class="nk-block-head-content">
                <h3 class="nk-block-title page-title">Draggable Dashboard</h3>
                <div class="nk-block-des text-soft">
                  <p>Drag cards by the handle <em class="icon ni ni-move align-middle"></em>. Layout is saved to localStorage.</p>
                </div>
              </div>
              <div class="nk-block-head-content align-self-start d-none d-md-block">
                <button class="btn btn-primary" @click="resetLayout">
                  <em class="icon ni ni-reload-alt"></em>
                  <span>Reset layout</span>
                </button>
              </div>
            </div>
          </div>

          <!-- KPI Row (4 columns) -->
          <div class="nk-block">
            <div class="row g-gs">
              <div class="col-xxl-3 col-md-6" v-for="colId in KPI_COLUMN_IDS" :key="colId">
                <div class="dd-dropzone" :id="colId">
                  <div
                    class="card draggable"
                    v-for="cardId in layout[colId]"
                    :key="cardId"
                    :data-id="cardId"
                  >
                    <div class="card-inner">
                      <div class="card-title-group">
                        <div class="card-title"><h6 class="title">{{ cards[cardId].title }}</h6></div>
                        <div class="card-tools">
                          <a href="javascript:void(0)" class="btn btn-xs btn-light drag-handle" title="Drag">
                            <em class="icon ni ni-move"></em>
                          </a>
                        </div>
                      </div>
                      <div class="nk-block">
                        <!-- Demo content per card -->
                        <component :is="cards[cardId].component" />
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Main Row (2 columns) -->
          <div class="nk-block">
            <div class="row g-gs">
              <div class="col-xxl-6" v-for="colId in MAIN_COLUMN_IDS" :key="colId">
                <div class="dd-dropzone" :id="colId">
                  <div
                    class="card draggable"
                    v-for="cardId in layout[colId]"
                    :key="cardId"
                    :data-id="cardId"
                  >
                    <div class="card-inner">
                      <div class="card-title-group">
                        <div class="card-title"><h6 class="title">{{ cards[cardId].title }}</h6></div>
                        <div class="card-tools">
                          <a href="javascript:void(0)" class="btn btn-xs btn-light drag-handle" title="Drag">
                            <em class="icon ni ni-move"></em>
                          </a>
                        </div>
                      </div>
                      <div class="nk-block">
                        <component :is="cards[cardId].component" />
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref, nextTick } from 'vue'
import Sortable from 'sortablejs'

// --- Types ---
export type Layout = Record<string, string[]>

// --- Constants ---
const KPI_COLUMN_IDS = [
  'col-kpi-1', 'col-kpi-2', 'col-kpi-3', 'col-kpi-4',
] as const
const MAIN_COLUMN_IDS = [
  'col-main-1', 'col-main-2',
] as const
const COLUMN_IDS = [...KPI_COLUMN_IDS, ...MAIN_COLUMN_IDS]

const STORAGE_KEY = 'cfs-dashboard-layout-v1'

// --- Demo Cards (replace with your own) ---
const KpiA = {
  template: `<div class='align-center'>
    <div class='nk-ecwg nk-ecwg6'>
      <div class='nk-ecwg6-ck'>
        <div class='amount h3 mb-1'>MUR 2.41M</div>
        <div class='sub-text'>Total Billed (YTD)</div>
      </div>
      <div class='progress progress-sm mt-3'>
        <div class='progress-bar' role='progressbar' style='width: 62%'></div>
      </div>
    </div>
  </div>`
}
const KpiB = {
  template: `<div>
    <div class='fs-14 text-soft mb-1'>Charges by Frequency</div>
    <ul class='nk-store-statistics'>
      <li class='item'>Daily <span class='badge bg-outline-primary'>124</span></li>
      <li class='item'>Monthly <span class='badge bg-outline-primary'>58</span></li>
      <li class='item'>Quarterly <span class='badge bg-outline-primary'>12</span></li>
    </ul>
  </div>`
}
const KpiC = {
  template: `<div>
    <div class='fs-14 text-soft mb-1'>Fee Types</div>
    <ul class='nk-store-statistics'>
      <li class='item'>Flat <span class='badge bg-outline-secondary'>72</span></li>
      <li class='item'>Variable <span class='badge bg-outline-secondary'>43</span></li>
      <li class='item'>Tiered <span class='badge bg-outline-secondary'>11</span></li>
    </ul>
  </div>`
}
const KpiD = {
  template: `<div>
    <div class='d-flex align-center justify-between'>
      <div>
        <div class='fs-14 text-soft'>New vs Mismatch</div>
        <div class='lead-text'>32 / 7</div>
      </div>
      <div class='circle-progress'>
        <svg width='48' height='48'>
          <circle cx='24' cy='24' r='20' stroke-width='6' stroke-opacity='.2' stroke='currentColor' fill='none'/>
          <circle cx='24' cy='24' r='20' stroke-width='6' stroke='currentColor' fill='none' stroke-dasharray='126' stroke-dashoffset='76'/>
        </svg>
      </div>
    </div>
  </div>`
}

const MainA = {
  template: `<div>
    <p class='text-soft mb-2'>Recent Activity</p>
    <ul class='nk-support mb-0'>
      <li class='nk-support-item'>Imported invoice <strong>MCB_2021_12.xlsx</strong></li>
      <li class='nk-support-item'>Cross-check completed for <strong>TRP1767E</strong></li>
      <li class='nk-support-item'>Added 3 manual mappings</li>
    </ul>
  </div>`
}

const MainB = {
  template: `<div>
    <p class='text-soft mb-2'>Notes</p>
    <ul class='list list-sm'>
      <li>Validate Madagascar lounge fees</li>
      <li>Confirm domestic/international rule for issuer</li>
      <li>Snapshot KPI charts for client review</li>
    </ul>
  </div>`
}

const cards: Record<string, { title: string; component: any }> = {
  'kpi-total-billed': { title: 'Total Billed', component: KpiA },
  'kpi-frequency': { title: 'Charges by Frequency', component: KpiB },
  'kpi-fee-type': { title: 'Fee Types', component: KpiC },
  'kpi-mismatch': { title: 'New vs Mismatch', component: KpiD },
  'main-activity': { title: 'Recent Activity', component: MainA },
  'main-notes': { title: 'Notes', component: MainB },
}

// --- Default Layout ---
const DEFAULT_LAYOUT: Layout = {
  'col-kpi-1': ['kpi-total-billed'],
  'col-kpi-2': ['kpi-frequency'],
  'col-kpi-3': ['kpi-fee-type'],
  'col-kpi-4': ['kpi-mismatch'],
  'col-main-1': ['main-activity'],
  'col-main-2': ['main-notes'],
}

// --- State ---
const layout = ref<Layout>(readLayout() ?? structuredClone(DEFAULT_LAYOUT))

// --- Helpers ---
function readLayout(): Layout | null {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (!raw) return null
    const parsed = JSON.parse(raw)
    // basic shape guard
    if (parsed && typeof parsed === 'object') return parsed as Layout
    return null
  } catch {
    return null
  }
}

function writeLayout(next: Layout) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(next))
}

function resetLayout() {
  layout.value = structuredClone(DEFAULT_LAYOUT)
  writeLayout(layout.value)
  nextTick(() => mountSortables(true))
}

function captureLayoutFromDOM(): Layout {
  const next: Layout = {}
  for (const colId of COLUMN_IDS) {
    const el = document.getElementById(colId)
    const ids: string[] = []
    if (el) {
      el.querySelectorAll<HTMLElement>('[data-id]')
        .forEach(node => ids.push(String(node.dataset.id)))
    }
    next[colId] = ids
  }
  return next
}

// Keep references so we can destroy/re-init when needed
let sortables: Sortable[] = []

function mountSortables(reinit = false) {
  if (reinit) {
    sortables.forEach(s => s.destroy())
    sortables = []
  }

  for (const colId of COLUMN_IDS) {
    const el = document.getElementById(colId)
    if (!el) continue

    const sortable = Sortable.create(el, {
      group: 'dashboard',
      animation: 150,
      handle: '.drag-handle',
      ghostClass: 'drag-ghost',
      chosenClass: 'drag-chosen',
      dragClass: 'drag-dragging',
      forceFallback: false,
      onEnd: () => {
        const next = captureLayoutFromDOM()
        layout.value = next
        writeLayout(next)
      },
    })
    sortables.push(sortable)
  }
}

onMounted(async () => {
  await nextTick()
  mountSortables()
})
</script>

<style scoped>
.dd-dropzone {
  min-height: 12px;
}
.card.draggable {
  cursor: default;
  margin-bottom: 1rem;
}
.drag-handle {
  cursor: grab;
}
.drag-ghost {
  opacity: 0.5;
}
.drag-chosen {
  box-shadow: 0 0 0 2px rgba(44, 116, 255, 0.25) inset;
}
.drag-dragging {
  opacity: 0.9;
}
/* Optional: tighten default card spacing inside KPI blocks */
.nk-ecwg6-ck .amount { font-weight: 600; }
.circle-progress svg { display: block; }
</style>
