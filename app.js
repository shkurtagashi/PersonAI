const topicSeed = [
  {
    id: "generative-ai",
    name: "Generative AI",
    category: "Technology",
    color: "#638761",
    tint: "#edf3e9",
    icon: "✳",
    summary: "From a new way to process language to tools used by millions, generative AI has moved quickly. These milestones explain the ideas and decisions behind the current wave.",
    events: [
      {
        id: "transformer-paper",
        date: "2017-06-12",
        title: "The Transformer architecture is introduced",
        description: "Researchers at Google publish “Attention Is All You Need,” proposing an attention-based architecture that becomes foundational to many later language models.",
        source: "Research paper",
        url: "https://arxiv.org/abs/1706.03762",
      },
      {
        id: "chatgpt-launch",
        date: "2022-11-30",
        title: "ChatGPT brings conversational AI to the public",
        description: "OpenAI releases ChatGPT as a free research preview, making a conversational interface to a large language model widely accessible.",
        source: "OpenAI",
        url: "https://openai.com/index/chatgpt/",
      },
      {
        id: "gpt4-launch",
        date: "2023-03-14",
        title: "GPT-4 expands the capabilities of large language models",
        description: "OpenAI introduces GPT-4, describing a model that can accept both text and image inputs and perform strongly on a range of professional and academic benchmarks.",
        source: "OpenAI",
        url: "https://openai.com/index/gpt-4-research/",
      },
      {
        id: "eu-ai-act",
        date: "2024-08-01",
        title: "The EU AI Act enters into force",
        description: "The European Union's first comprehensive AI regulation enters into force, setting a risk-based framework with obligations phased in over time.",
        source: "European Commission",
        url: "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai",
      },
    ],
  },
  {
    id: "gene-editing",
    name: "Gene editing",
    category: "Medicine",
    color: "#a16c53",
    tint: "#f7eee8",
    icon: "✳",
    summary: "A basic research discovery became a treatment pathway in little more than a decade. Follow the science, recognition, and first regulatory approvals.",
    events: [
      {
        id: "crispr-2012",
        date: "2012-08-17",
        title: "CRISPR is demonstrated as a programmable editing tool",
        description: "Jennifer Doudna, Emmanuelle Charpentier, and colleagues show how CRISPR-Cas9 can be programmed to cut DNA at chosen sites, opening a new route for genome editing.",
        source: "Science",
        url: "https://www.science.org/doi/10.1126/science.1225829",
      },
      {
        id: "crispr-nobel",
        date: "2020-10-07",
        title: "The CRISPR-Cas9 discovery receives the Nobel Prize",
        description: "The Nobel Committee awards the 2020 chemistry prize to Emmanuelle Charpentier and Jennifer A. Doudna for developing a method for genome editing.",
        source: "Nobel Prize",
        url: "https://www.nobelprize.org/prizes/chemistry/2020/summary/",
      },
      {
        id: "casgevy-uk",
        date: "2023-11-16",
        title: "The UK authorizes the first CRISPR-based medicine",
        description: "The Medicines and Healthcare products Regulatory Agency authorizes Casgevy for eligible patients with sickle cell disease and transfusion-dependent beta thalassaemia.",
        source: "UK Government",
        url: "https://www.gov.uk/government/news/uk-medicines-regulator-approves-world-first-gene-therapy-for-sickle-cell-disease-and-transfusion-dependent-beta-thalassaemia",
      },
      {
        id: "casgevy-fda",
        date: "2023-12-08",
        title: "The FDA approves a CRISPR-based treatment for sickle cell disease",
        description: "The US Food and Drug Administration approves Casgevy for patients aged 12 and older with sickle cell disease, marking the first FDA-approved therapy using CRISPR/Cas9.",
        source: "US FDA",
        url: "https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapies-treat-patients-sickle-cell-disease",
      },
    ],
  },
  {
    id: "climate-action",
    name: "Climate action",
    category: "Climate",
    color: "#58868a",
    tint: "#eaf3f2",
    icon: "↗",
    summary: "Global climate agreements set shared goals, then reporting and assessments track how the world is progressing. These milestones offer a useful starting frame.",
    events: [
      {
        id: "kyoto-protocol",
        date: "1997-12-11",
        title: "The Kyoto Protocol is adopted",
        description: "Parties to the UN climate convention adopt the Kyoto Protocol, establishing legally binding emissions-reduction commitments for many industrialized countries.",
        source: "UNFCCC",
        url: "https://unfccc.int/kyoto_protocol",
      },
      {
        id: "paris-agreement",
        date: "2015-12-12",
        title: "Countries adopt the Paris Agreement",
        description: "Nearly every country adopts a climate treaty to limit global warming, pursue efforts toward 1.5°C, and strengthen adaptation and climate finance.",
        source: "UNFCCC",
        url: "https://unfccc.int/process-and-meetings/the-paris-agreement",
      },
      {
        id: "ipcc-synthesis",
        date: "2023-03-20",
        title: "The IPCC publishes its Sixth Assessment synthesis",
        description: "The synthesis report brings together evidence from the IPCC's sixth assessment cycle and says rapid, deep emissions cuts are needed this decade.",
        source: "IPCC",
        url: "https://www.ipcc.ch/report/ar6/syr/",
      },
      {
        id: "global-stocktake",
        date: "2023-12-13",
        title: "COP28 concludes the first global stocktake",
        description: "Countries conclude the first global assessment under the Paris Agreement, calling for a transition away from fossil fuels in energy systems.",
        source: "UN Climate Change",
        url: "https://unfccc.int/cop28",
      },
    ],
  },
  {
    id: "modernist-literature",
    name: "Modernist literature",
    category: "Literature",
    color: "#8a7195",
    tint: "#f1edf4",
    icon: "¶",
    summary: "Modernist writing reshaped the novel and poetry through new forms, shifting perspectives, and experiments with time. These works sit near the center of that change.",
    events: [
      {
        id: "ulysses",
        date: "1922-02-02",
        title: "James Joyce publishes Ulysses",
        description: "Sylvia Beach publishes Joyce's novel in Paris on his fortieth birthday. Its experiments with language and a single day in Dublin become a landmark of modernist fiction.",
        source: "British Library",
        url: "https://www.bl.uk/collection-items/ulysses-by-james-joyce",
      },
      {
        id: "waste-land",
        date: "1922-10-01",
        title: "T. S. Eliot's The Waste Land appears in print",
        description: "Eliot's influential poem is published in the first issue of The Criterion, a literary review he founded and edited.",
        source: "Poetry Foundation",
        url: "https://www.poetryfoundation.org/poems/47311/the-waste-land",
      },
      {
        id: "mrs-dalloway",
        date: "1925-05-14",
        title: "Virginia Woolf publishes Mrs Dalloway",
        description: "Woolf's novel follows one day in London through shifting interior perspectives, a defining example of modernist stream-of-consciousness narration.",
        source: "The British Library",
        url: "https://www.bl.uk/20th-century-literature/articles/an-introduction-to-mrs-dalloway",
      },
      {
        id: "to-the-lighthouse",
        date: "1927-05-05",
        title: "To the Lighthouse extends Woolf's formal experiments",
        description: "Woolf publishes a novel that moves through memory, perception, and time, cementing her place among the central experimental writers of the period.",
        source: "The British Library",
        url: "https://www.bl.uk/collection-items/to-the-lighthouse-by-virginia-woolf",
      },
    ],
  },
];

const STORAGE_KEYS = {
  topics: "context-atlas-topics",
  saved: "context-atlas-saved-events",
};

const topicNav = document.querySelector("#topic-nav");
const topicCards = document.querySelector("#topic-cards");
const timelineList = document.querySelector("#timeline-list");
const timelineSummary = document.querySelector("#timeline-summary");
const searchInput = document.querySelector("#search-input");
const sortOrder = document.querySelector("#sort-order");
const dialog = document.querySelector("#topic-dialog");
const topicForm = document.querySelector("#topic-form");
const topicNameInput = document.querySelector("#topic-name");
const toast = document.querySelector("#toast");

let topics = loadTopics();
let savedEvents = loadSavedEvents();
let activeTopicId = topics.some((topic) => topic.id === "generative-ai")
  ? "generative-ai"
  : topics[0]?.id;
let currentView = "overview";
let searchQuery = "";
let toastTimeout;

function loadTopics() {
  try {
    const stored = JSON.parse(localStorage.getItem(STORAGE_KEYS.topics));
    if (Array.isArray(stored) && stored.length > 0) return stored;
  } catch (error) {
    console.warn("Could not read saved topics.", error);
  }
  return topicSeed;
}

function loadSavedEvents() {
  try {
    const stored = JSON.parse(localStorage.getItem(STORAGE_KEYS.saved));
    return Array.isArray(stored) ? stored : [];
  } catch (error) {
    console.warn("Could not read saved events.", error);
    return [];
  }
}

function persist(key, value) {
  try {
    localStorage.setItem(key, JSON.stringify(value));
  } catch (error) {
    console.error("Could not save your changes in this browser.", error);
    showToast("Couldn't save changes in this browser.");
  }
}

function getTopicColor(topic) {
  return topic.color || "#73846e";
}

function getTopicTint(topic) {
  return topic.tint || "#eef1ea";
}

function getAllEvents() {
  return topics.flatMap((topic) =>
    (topic.events || []).map((event) => ({ ...event, topicId: topic.id, topicName: topic.name })),
  );
}

function formatDate(dateString, includeYear = true) {
  const date = new Date(`${dateString}T12:00:00`);
  const options = { month: "short", day: "numeric" };
  if (includeYear) options.year = "numeric";
  return new Intl.DateTimeFormat("en", options).format(date);
}

function renderTopicNavigation() {
  topicNav.innerHTML = topics
    .map(
      (topic) => `
        <button class="topic-link ${currentView === "overview" && activeTopicId === topic.id ? "active" : ""}" type="button" data-topic-id="${escapeAttribute(topic.id)}" style="--topic-color:${escapeAttribute(getTopicColor(topic))}" title="${escapeAttribute(topic.name)}">
          <span class="topic-dot" aria-hidden="true"></span><span>${escapeHtml(topic.name)}</span>
        </button>`,
    )
    .join("");
}

function renderTopicCards() {
  const visibleTopics = topics.filter((topic) => {
    if (!searchQuery) return true;
    const query = searchQuery.toLowerCase();
    return topic.name.toLowerCase().includes(query)
      || topic.category.toLowerCase().includes(query)
      || (topic.events || []).some((event) => `${event.title} ${event.description}`.toLowerCase().includes(query));
  });

  document.querySelector("#topic-count").textContent = `(${topics.length})`;
  topicCards.innerHTML = visibleTopics
    .map((topic) => {
      const eventCount = (topic.events || []).length;
      return `
        <button class="topic-card ${activeTopicId === topic.id && currentView === "overview" ? "selected" : ""}" type="button" data-topic-id="${escapeAttribute(topic.id)}" style="--topic-color:${escapeAttribute(getTopicColor(topic))};--topic-tint:${escapeAttribute(getTopicTint(topic))}">
          <span class="topic-card-top"><span class="topic-glyph" aria-hidden="true">${escapeHtml(topic.icon || topic.name.charAt(0).toUpperCase())}</span><span class="topic-arrow" aria-hidden="true">↗</span></span>
          <span><span class="topic-card-name">${escapeHtml(topic.name)}</span><span class="topic-card-meta">${eventCount ? `${eventCount} key moments` : "Timeline ready to grow"}</span></span>
        </button>`;
    })
    .join("");

  if (visibleTopics.length === 0) {
    topicCards.innerHTML = `<div class="empty-state">No topics match “${escapeHtml(searchQuery)}”. Try another search or add a new topic.</div>`;
  }
}

function renderTimeline() {
  const topic = topics.find((item) => item.id === activeTopicId);
  const title = currentView === "saved" ? "Saved events" : topic?.name || "Your topics";
  document.querySelector("#timeline-title").textContent = title;
  document.querySelector("#timeline-eyebrow").textContent = currentView === "saved"
    ? "MOMENTS YOU'VE KEPT CLOSE"
    : "A TIMELINE TO GET YOU UP TO SPEED";
  document.querySelector("#breadcrumb-current").textContent = currentView === "saved" ? "Saved events" : title;
  const icon = document.querySelector("#active-topic-icon");
  icon.textContent = currentView === "saved" ? "♡" : topic?.icon || "✳";
  icon.style.setProperty("--topic-color", currentView === "saved" ? "#728b69" : getTopicColor(topic || {}));
  icon.style.setProperty("--topic-tint", currentView === "saved" ? "#edf3e9" : getTopicTint(topic || {}));

  let events = currentView === "saved"
    ? getAllEvents().filter((event) => savedEvents.includes(event.id))
    : (topic?.events || []).map((event) => ({ ...event, topicId: topic.id, topicName: topic.name }));

  if (searchQuery) {
    const query = searchQuery.toLowerCase();
    events = events.filter((event) => `${event.title} ${event.description} ${event.source} ${event.topicName}`.toLowerCase().includes(query));
  }
  if (sortOrder.value === "newest") events.sort((a, b) => b.date.localeCompare(a.date));
  else events.sort((a, b) => a.date.localeCompare(b.date));

  timelineSummary.textContent = currentView === "saved"
    ? `${events.length} ${events.length === 1 ? "moment" : "moments"} saved across your topics.`
    : topic?.summary || "Your chronology will take shape as you add events and sources.";

  timelineList.innerHTML = events
    .map(
      (event) => `
        <article class="event-card">
          <div class="event-date">${formatDate(event.date, false)}<span class="date-year">${new Date(`${event.date}T12:00:00`).getFullYear()}</span></div>
          <div class="event-content">
            ${currentView === "saved" ? `<p class="event-topic-label">${escapeHtml(event.topicName)}</p>` : ""}
            <h3>${escapeHtml(event.title)}</h3>
            <p>${escapeHtml(event.description)}</p>
          </div>
          <div class="event-actions">
            <a class="source-link" href="${escapeAttribute(event.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(event.source)} <span aria-hidden="true">↗</span></a>
            <button class="save-event ${savedEvents.includes(event.id) ? "saved" : ""}" type="button" data-event-id="${escapeAttribute(event.id)}" aria-label="${savedEvents.includes(event.id) ? "Remove saved event" : "Save event"}" title="${savedEvents.includes(event.id) ? "Remove from saved" : "Save event"}">
              <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3.5h10a1 1 0 0 1 1 1v12l-6-3.7-6 3.7v-12a1 1 0 0 1 1-1Z"/></svg>
            </button>
          </div>
        </article>`,
    )
    .join("");

  if (events.length === 0) {
    const message = currentView === "saved"
      ? "No saved events yet. Bookmark a moment from any timeline to keep it here."
      : searchQuery
        ? `No events match “${escapeHtml(searchQuery)}” in this timeline.`
        : "This topic is ready for its first event. Add a source and start building your chronology.";
    timelineList.innerHTML = `<div class="empty-state">${message}</div>`;
  }
}

function render() {
  renderTopicNavigation();
  renderTopicCards();
  renderTimeline();
  document.querySelector("#saved-count").textContent = String(savedEvents.length);
  document.querySelectorAll(".nav-link").forEach((button) => {
    button.classList.toggle("active", button.dataset.view === currentView);
  });
  document.querySelector("#topics-section").hidden = currentView === "saved";
}

function selectTopic(topicId) {
  activeTopicId = topicId;
  currentView = "overview";
  render();
}

function showToast(message) {
  toast.textContent = message;
  toast.classList.add("visible");
  window.clearTimeout(toastTimeout);
  toastTimeout = window.setTimeout(() => toast.classList.remove("visible"), 2500);
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (character) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
  })[character]);
}

function escapeAttribute(value) {
  return escapeHtml(value);
}

function openTopicDialog() {
  topicForm.reset();
  dialog.showModal();
  topicNameInput.focus();
}

document.querySelector("#add-topic-open").addEventListener("click", openTopicDialog);
document.querySelector("#add-topic-main").addEventListener("click", openTopicDialog);
document.querySelector("#dialog-close").addEventListener("click", () => dialog.close());
document.querySelector("#dialog-cancel").addEventListener("click", () => dialog.close());
document.querySelector("#explore-featured").addEventListener("click", () => {
  document.querySelector("#topics-section").scrollIntoView({ behavior: "smooth", block: "start" });
});
document.querySelector("#browse-topics").addEventListener("click", () => {
  document.querySelector("#topics-section").scrollIntoView({ behavior: "smooth", block: "start" });
});

topicForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const name = topicNameInput.value.trim();
  if (!name) return;
  if (topics.some((topic) => topic.name.toLowerCase() === name.toLowerCase())) {
    showToast("That topic is already in your atlas.");
    topicNameInput.focus();
    return;
  }

  const palette = [
    { color: "#7a825e", tint: "#f0f1e8" },
    { color: "#66848c", tint: "#eaf1f2" },
    { color: "#9b725e", tint: "#f4ede8" },
    { color: "#806c91", tint: "#f0edf3" },
  ];
  const colors = palette[topics.length % palette.length];
  const topic = {
    id: `topic-${Date.now()}`,
    name,
    category: "Personal",
    icon: name.charAt(0).toUpperCase(),
    ...colors,
    summary: "Your chronology will take shape as you collect useful events and sources for this topic.",
    events: [],
  };
  topics = [...topics, topic];
  persist(STORAGE_KEYS.topics, topics);
  dialog.close();
  selectTopic(topic.id);
  showToast(`“${name}” added to your topics.`);
});

topicNav.addEventListener("click", (event) => {
  const button = event.target.closest("[data-topic-id]");
  if (button) selectTopic(button.dataset.topicId);
});
topicCards.addEventListener("click", (event) => {
  const button = event.target.closest("[data-topic-id]");
  if (button) selectTopic(button.dataset.topicId);
});

document.querySelectorAll(".nav-link").forEach((button) => {
  button.addEventListener("click", () => {
    currentView = button.dataset.view;
    render();
  });
});

timelineList.addEventListener("click", (event) => {
  const button = event.target.closest("[data-event-id]");
  if (!button) return;
  const eventId = button.dataset.eventId;
  savedEvents = savedEvents.includes(eventId)
    ? savedEvents.filter((savedId) => savedId !== eventId)
    : [...savedEvents, eventId];
  persist(STORAGE_KEYS.saved, savedEvents);
  render();
});

searchInput.addEventListener("input", () => {
  searchQuery = searchInput.value.trim();
  renderTopicCards();
  renderTimeline();
});
sortOrder.addEventListener("change", renderTimeline);

document.addEventListener("keydown", (event) => {
  if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    searchInput.focus();
  }
  if (event.key === "Escape" && dialog.open) dialog.close();
});

document.querySelector("#today-label").textContent = new Intl.DateTimeFormat("en", {
  weekday: "long",
  month: "long",
  day: "numeric",
}).format(new Date()).toUpperCase();

render();
