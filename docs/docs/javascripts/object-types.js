// Suche in der Übersicht der Objektarten (reference/object-types.md)
(function () {
  "use strict";

  // Groß-/Kleinschreibung, Umlaute (ä = ae) und Leerzeichen spielen bei der Suche keine Rolle,
  // damit z. B. "Grünfläche" auch "BP_GruenFlaeche" findet.
  function normalize(text) {
    return text
      .toLowerCase()
      .replace(/ä/g, "ae")
      .replace(/ö/g, "oe")
      .replace(/ü/g, "ue")
      .replace(/ß/g, "ss")
      .replace(/[^a-z0-9_.§]+/g, "");
  }

  function setup(root) {
    var input = root.querySelector(".object-types__input");
    var blocks = Array.prototype.slice.call(root.querySelectorAll(".tabbed-block"));
    var tabbed = root.querySelector(".tabbed-set");
    var radios = tabbed ? Array.prototype.slice.call(tabbed.querySelectorAll(":scope > input")) : [];
    var labels = tabbed ? Array.prototype.slice.call(tabbed.querySelectorAll(".tabbed-labels > label")) : [];
    if (!input || !blocks.length) {
      return;
    }

    // Trefferzahl im Tab-Titel; das Theme legt den Titel teils in einen Link innerhalb des Labels
    function setHits(label, text) {
      var host = label.querySelector("a") || label;
      var span = host.querySelector(".object-types__hits");
      if (!span) {
        span = document.createElement("span");
        span.className = "object-types__hits";
        host.appendChild(span);
      }
      span.textContent = text;
    }

    var rows = [];
    blocks.forEach(function (block, index) {
      block.querySelectorAll("tbody tr").forEach(function (row) {
        rows.push({ row: row, block: index, text: normalize(row.textContent) });
      });
      var empty = document.createElement("p");
      empty.className = "object-types__empty";
      empty.textContent = "Keine passende Objektart gefunden.";
      empty.hidden = true;
      block.appendChild(empty);
    });

    function filter() {
      var terms = input.value.split(/\s+/).map(normalize).filter(Boolean);
      var hits = blocks.map(function () { return 0; });

      rows.forEach(function (item) {
        var match = terms.every(function (term) { return item.text.indexOf(term) !== -1; });
        item.row.hidden = !match;
        if (match) {
          hits[item.block] += 1;
        }
      });

      blocks.forEach(function (block, index) {
        // Planart-Überschrift und Tabelle ausblenden, wenn keine Zeile passt
        block.querySelectorAll("table").forEach(function (table) {
          var visible = table.querySelector("tbody tr:not([hidden])") !== null;
          var wrapper = table.closest(".md-typeset__scrollwrap") || table;
          wrapper.hidden = !visible;
          var heading = wrapper.previousElementSibling;
          while (heading && !heading.classList.contains("object-types__group") && !heading.textContent.trim()) {
            heading = heading.previousElementSibling;
          }
          if (heading && heading.classList.contains("object-types__group")) {
            heading.hidden = !visible;
          }
        });
        block.querySelector(".object-types__empty").hidden = hits[index] > 0;
        if (labels[index]) {
          setHits(labels[index], terms.length ? " (" + hits[index] + ")" : "");
        }
      });

      // Zum Tab mit Treffern wechseln, wenn der aktive Tab keine hat
      var active = radios.findIndex(function (radio) { return radio.checked; });
      if (terms.length && active !== -1 && hits[active] === 0) {
        var other = hits.findIndex(function (count) { return count > 0; });
        if (other !== -1 && radios[other]) {
          radios[other].click();
          return;
        }
      }
      // Die Trefferzahl ändert die Breite der Tab-Titel: Markierung des aktiven Tabs neu ausrichten lassen
      if (active !== -1) {
        radios[active].dispatchEvent(new Event("change"));
      }
    }

    input.addEventListener("input", filter);

    var query = new URLSearchParams(window.location.search).get("q");
    if (query) {
      input.value = query;
      filter();
    }
  }

  function init() {
    document.querySelectorAll(".object-types").forEach(setup);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(init);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
