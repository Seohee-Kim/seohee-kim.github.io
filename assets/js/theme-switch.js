/**
 * 검색창 오른쪽에 라이트/다크 전환 버튼을 추가한다.
 * 전환은 Chirpy의 Theme.update()로 처리해 저장 방식과 화면 반영을 테마와 똑같이 맞춘다.
 * 기본값(다크 모드)은 _includes/metadata-hook.html에서 첫 화면을 그리기 전에 정한다.
 */
(function () {
  'use strict';

  function init() {
    var topbar = document.getElementById('topbar');

    // theme_mode를 light나 dark로 고정하면 전환할 수 없으므로 버튼을 만들지 않는다.
    if (!topbar || typeof Theme === 'undefined' || !Theme.isToggleable) {
      return;
    }

    var root = document.documentElement;
    var button = document.createElement('button');
    button.type = 'button';
    button.id = 'topbar-mode-switch';
    button.className = 'btn';
    button.innerHTML =
      '<i class="fa-regular fa-sun to-light" aria-hidden="true"></i>' +
      '<i class="fa-regular fa-moon to-dark" aria-hidden="true"></i>';
    topbar.appendChild(button);

    function currentTheme() {
      return root.getAttribute('data-bs-theme') === 'light' ? 'light' : 'dark';
    }

    function updateLabel() {
      var label = currentTheme() === 'dark' ? '라이트 모드로 전환' : '다크 모드로 전환';
      button.setAttribute('aria-label', label);
      button.setAttribute('title', label);
    }

    button.addEventListener('click', function () {
      Theme.update(currentTheme() === 'dark' ? 'light' : 'dark');
      updateLabel();
    });

    updateLabel();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
