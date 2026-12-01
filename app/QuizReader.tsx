import { useState, useSyncExternalStore } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import type { Quiz, QuizQuestion } from './quizzes';
import { readQuizProgress, writeQuizProgress, subscribeQuizProgress, serverQuizProgress, type QuestionProgress } from './quiz-progress';

export const questionAnchor = (q: QuizQuestion) => `question-${q.id}`;
export const questionLabel = (q: QuizQuestion, pt: boolean) => `${pt ? 'Questão' : 'Question'} ${q.id}`;

export function QuizMarkdown({ children, inline = false }: { children: string; inline?: boolean }) {
  return <ReactMarkdown remarkPlugins={[remarkGfm, remarkMath]} rehypePlugins={[rehypeKatex]}
    components={inline ? { p: ({ children }: { children?: React.ReactNode }) => <span>{children}</span> } : {}}>{children}</ReactMarkdown>;
}

export function QuizReader({ quiz, revision }: { quiz: Quiz; revision: string }) {
  const pt = quiz.language === 'pt';
  const key = `course-quiz:v1:${quiz.courseKey}:${quiz.language}:${quiz.moduleKey}:${revision}`;
  const progress = useSyncExternalStore(subscribeQuizProgress, () => readQuizProgress(key), serverQuizProgress);
  const [resetPending, setResetPending] = useState(false);
  const update = (id: string, next: QuestionProgress) => writeQuizProgress(key, { ...readQuizProgress(key), [id]: next });
  const scored = quiz.questions.filter(q => q.type === 'single');
  const checked = scored.filter(q => progress[q.id]?.checked && progress[q.id].values.length);
  const correct = checked.filter(q => progress[q.id].values[0] === q.correct).length;
  const unscored = quiz.questions.filter(q => q.type === 'unscored').length;

  return <>
    <div className="quiz-intro">
      <p>{pt ? 'Escolha uma alternativa e selecione “Conferir”. Suas respostas ficam salvas apenas neste navegador.' : 'Choose an option and select “Check”. Your answers are saved only in this browser.'}</p>
      {unscored > 0 && <p>{pt ? `${unscored} questões deste capítulo ainda não têm gabarito publicado.` : `${unscored} questions in this chapter do not have a published answer key yet.`}</p>}
      <noscript><p>{pt ? 'Ative o JavaScript para conferir as respostas.' : 'Enable JavaScript to check your answers.'}</p></noscript>
      {scored.length > 0 && <div className="quiz-summary">
        <p role="status">{pt ? `Conferidas: ${checked.length} / ${scored.length} · Acertos: ${correct}` : `Checked: ${checked.length} / ${scored.length} · Correct: ${correct}`}</p>
        {resetPending ? <span className="quiz-reset-confirm js-only">
          <span>{pt ? 'Apagar as respostas deste capítulo?' : 'Clear the answers for this chapter?'}</span>
          <button type="button" onClick={() => { writeQuizProgress(key, {}); setResetPending(false); }}>{pt ? 'Apagar' : 'Clear'}</button>
          <button type="button" onClick={() => setResetPending(false)}>{pt ? 'Cancelar' : 'Cancel'}</button>
        </span> : <button type="button" className="js-only" onClick={() => setResetPending(true)}>{pt ? 'Recomeçar' : 'Start over'}</button>}
      </div>}
    </div>
    <div className="lecture-prose quiz-prose">
      {quiz.questions.map(q => {
        const state = progress[q.id] ?? { values: [] };
        const selected = state.values[0];
        const checkedNow = Boolean(state.checked && selected);
        const anchor = questionAnchor(q);
        return <section key={q.id} className="quiz-question" id={anchor}>
          <h2 className="markdown-h2" id={`${anchor}-title`}>{questionLabel(q, pt)}</h2>
          <div className="quiz-prompt"><QuizMarkdown>{q.prompt}</QuizMarkdown></div>
          <div className="quiz-controls js-only">
            {q.options && <fieldset aria-labelledby={`${anchor}-title`}>
              {q.options.map(option => <label key={option.value} className={`quiz-option ${checkedNow ? (option.value === q.correct ? 'is-correct' : option.value === selected ? 'is-incorrect' : '') : ''}`}>
                <input type="radio" name={anchor} value={option.value} checked={selected === option.value}
                  onChange={() => update(q.id, { values: [option.value] })} />
                <span className="quiz-option-value">{option.value}</span><span className="quiz-option-text"><QuizMarkdown inline>{option.text}</QuizMarkdown></span>
              </label>)}
            </fieldset>}
            {q.type === 'open' && <label className="quiz-draft-label">{pt ? 'Sua resposta ou anotações' : 'Your answer or notes'}
              <textarea rows={6} value={state.draft ?? ''} onChange={event => update(q.id, { ...state, draft: event.target.value })} />
            </label>}
            {q.type === 'single' && <>
              <div className="quiz-actions">
                <button type="button" className="quiz-check" disabled={!selected} onClick={() => update(q.id, { ...state, checked: true })}>{pt ? 'Conferir' : 'Check'}</button>
              </div>
              <p className={`quiz-feedback ${checkedNow ? (selected === q.correct ? 'is-correct' : 'is-incorrect') : ''}`} role="status">
                {checkedNow ? selected === q.correct ? (pt ? 'Correto.' : 'Correct.') : (pt ? `Ainda não. A alternativa correta é ${q.correct}.` : `Not quite. The correct option is ${q.correct}.`) : ''}
              </p>
            </>}
          </div>
          {q.type === 'unscored' && <p className="quiz-note">{pt ? 'Gabarito ainda não publicado.' : 'Answer key not published yet.'}</p>}
          <noscript>
            {q.options && <ol className="quiz-static-options">{q.options.map(option => <li key={option.value}><QuizMarkdown>{`**${option.value}.** ${option.text}`}</QuizMarkdown></li>)}</ol>}
          </noscript>
        </section>;
      })}
    </div>
  </>;
}
