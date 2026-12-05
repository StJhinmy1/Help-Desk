document.addEventListener("DOMContentLoaded", function () {
  document
    .querySelectorAll("input.form-control, textarea.form-control")
    .forEach(function (field) {
      const wrapper = document.createElement("div");
      wrapper.className = "glass-input-wrapper";
      field.parentNode.insertBefore(wrapper, field);
      wrapper.appendChild(field);
    });

  document.querySelectorAll("select.form-control").forEach(function (select) {
    const wrapper = document.createElement("div");
    wrapper.className = "glass-select-wrapper";

    const trigger = document.createElement("div");
    trigger.className = "glass-select-trigger";

    const labelSpan = document.createElement("span");
    labelSpan.textContent =
      select.options[select.selectedIndex]?.text || "Selecione...";

    const arrowSpan = document.createElement("span");
    arrowSpan.className = "glass-select-arrow";

    trigger.appendChild(labelSpan);
    trigger.appendChild(arrowSpan);

    const optionsBox = document.createElement("div");
    optionsBox.className = "glass-select-options";

    const optionsScroll = document.createElement("div");
    optionsScroll.className = "glass-select-options-scroll";

    Array.from(select.options).forEach(function (opt, index) {
      const item = document.createElement("div");
      item.className = "glass-select-option";
      item.textContent = opt.text;

      if (opt.disabled) item.classList.add("disabled");
      if (index === select.selectedIndex) item.classList.add("selected");

      item.addEventListener("click", function (e) {
        e.stopPropagation();
        if (opt.disabled) return;

        select.selectedIndex = index;
        select.dispatchEvent(new Event("change"));
        labelSpan.textContent = opt.text;

        optionsScroll
          .querySelectorAll(".glass-select-option")
          .forEach((el) => el.classList.remove("selected"));
        item.classList.add("selected");
        wrapper.classList.remove("open");
      });

      optionsScroll.appendChild(item);
    });

    optionsBox.appendChild(optionsScroll);

    trigger.addEventListener("click", function (e) {
      e.stopPropagation();
      document
        .querySelectorAll(".glass-select-wrapper.open")
        .forEach((other) => {
          if (other !== wrapper) other.classList.remove("open");
        });
      wrapper.classList.toggle("open");
    });

    select.parentNode.insertBefore(wrapper, select);
    select.classList.add("glass-select-native");
    wrapper.appendChild(select);
    wrapper.appendChild(trigger);
    wrapper.appendChild(optionsBox);
  });

  document.addEventListener("click", function () {
    document
      .querySelectorAll(".glass-select-wrapper.open")
      .forEach((wrapper) => wrapper.classList.remove("open"));
  });
});