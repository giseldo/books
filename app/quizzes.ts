import catalog from './generated/quizzes.json';

export type QuizQuestion = {
  id: string;
  prompt: string;
  /** single: com gabarito; unscored: sem gabarito no livro; open: dissertativa. */
  type: 'single' | 'unscored' | 'open';
  options?: { value: string; text: string }[];
  correct?: string;
};
export type Quiz = { courseKey: string; moduleKey: string; language: string; questions: QuizQuestion[] };
export const quizModules = catalog.modules;
export const quizFor = (course: string | null, module: string | null, language: string) =>
  quizModules.find(q => q.courseKey === course && q.moduleKey === module && q.language === language);
